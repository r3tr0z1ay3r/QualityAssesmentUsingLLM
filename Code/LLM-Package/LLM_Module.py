from dotenv import load_dotenv
import pandas as pd
import os
from groq import Groq

load_dotenv()
api_key = os.getenv('Groq_LLM')

def groq_DeepSeek_chat(message:dict):
  client = Groq(api_key=api_key)
  completion = client.chat.completions.create(
      model="deepseek-r1-distill-llama-70b",
      messages=[message],
      temperature=0.6,
      max_completion_tokens=4096,
      top_p=0.95,
      #response_format ={'type' : "json_object"},
      stream=False,
      stop=None,
  )
  print(f"LLM response is {completion.choices[0].message}")
  return completion.choices[0].message

def llama_3_70b_versatile(message:dict):
  client = Groq(api_key=api_key)
  try:
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[message],
        temperature=1,
        max_completion_tokens=4096,
        top_p=1,
        stream=False,
        response_format={"type": "json_object"},
        stop=None,
    )
  except:
    raise Exception("Rate limit exceeded. Please try again later.")

  return completion.choices[0].message.json

def gpt_oss_120b(message:dict):
  client = Groq(api_key=api_key)
  try:
    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[message],
        temperature=1,
        max_completion_tokens=4096,
        reasoning_effort="medium",
        top_p=1,
        stream=False,
        response_format={"type": "json_object"},
        stop=None,
    )
  except:
    raise Exception("Rate limit exceeded. Please try again later.")

  return completion.choices[0].message


5#Function to cleanup response of LLM into format
def response_Cleanup(response):
  try:
    end_of_think = response.content.find("json")
    if end_of_think == -1:
      end_of_think = response.content.find("</think>")
      response_stripped = response.content[end_of_think+8:]
    else:
      response_stripped = response.content[end_of_think+4:-4]
    #response_stripped_df = json_to_dataframe(response_stripped)
    return response_stripped
  except ValueError:
    print(response)
def response_Cleanup_llama(response):
  pos_brackets  = response[response.find("review")+9:-1]
  return pos_brackets


#Coversion of JSON to Dataframe
def json_to_dataframe(json):
    df = pd.read_json(json)
    return(df)

def run_LLM_100_batch(path):
    raw_df = pd.read_csv(path)
    samples100 = raw_df.iloc[0:100]
    samples100.drop_duplicates(inplace=False)
    #Divide into chunks of 12
    chunk_size = 12
    chunk_list = [samples100[i:i+chunk_size] for i in range(0,len(samples100),chunk_size)]
    responses = []
    for chunk in chunk_list:
        chunk_json = chunk.to_json(orient="records")
        prompt = f"""
                You are a product analyzer, You are tasked with going through the reviews and identifying the 5 key quality domains that can be assigned to each review which is relevant to the product. 
You are provided with a set of reviews alongside relevant details in JSON format.
        You are instructed to perform the following tasks:

        1. Go through each and every review and in a single word identify the best word to represent the product quality of the review relevant to the product being reviewed. Ensure that this word is not to specific to a single review or product
        2. Identify the overall sentiment behind the review
        3. Add the Identified quality domain and sentiment to the json object under "Quality_Domain" and "Sentiment"
        4. Generate a JSON_RESPONSE containing the updated json object, Ensure just the json formatted string is the only output. It should not be assigned to anything so that It can directly be the string can be directly converted into JSON format, Similar to the input given


        DO NOT OUTPUT ANYTHING OTHER THAN THE JSON CONTENT IN PLAIN TEXT WITHOUT MARKDOWN MARKING OR TAGS

        Following is the JSON Format of reviews mentioned
        {chunk_json}
        """
        api_prompt = {"role":"user",
                        "content" : prompt}
        response = gpt_oss_120b(api_prompt)
        #cleaned_up_response = response_Cleanup(response)
        responses.append(response)
    print("Finished Cleaning and Organizing responses")
    responses_df = []
    for response in responses:
        dataframe = json_to_dataframe(response)
        responses_df.append(dataframe)
    #print(responses_df)
    joined_Df = pd.concat(responses_df,ignore_index=True)
    print("Return dataframe of processed reviews")
    return joined_Df

def run_deepseekLLM_50_batch(dataFrame):
  chunk_size = 10
  chunk_list = [dataFrame[i:i+chunk_size] for i in range(0,len(dataFrame),chunk_size)]
  responses = []
  for chunk in chunk_list:
    chunk_json = chunk.to_json(orient="records")
    prompt = f"""
            You are provided with a set of reviews alongside relevant details in JSON format.
            You are instructed to perform the following tasks:

            1. Go through each and every review and in a single word identify the best word to represent the product quality of the review relevant to the product being reviewed. Ensure that this word is not to specific to a single review or product, Also ensure that negative versions of already specified quality domains should be clubbed together.
              Also Ensure that the domains aren't too varied and everything is represented strictly within 5-6 domains.
            2. Identify the overall sentiment behind the review,classified into either "Positive" and "Negative".
            3. Add the Identified quality domain and sentiment to the json object under "Quality_Domain" and "Sentiment"
            4. Generate a JSON_RESPONSE containing the updated json object

            DO NOT OUTPUT ANYTHING OTHER THAN THE JSON CONTENT , STRICTLY GENERATE ONLY THE JSON CONTENT

            Following is the JSON Format of reviews mentioned
            {chunk_json}
    """
    api_prompt = {"role":"user",
                  "content" : prompt}
    response = gpt_oss_120b(api_prompt)
    #cleaned_up_response = response_Cleanup(response)
    responses.append(response.content)
  outputDf = pd.DataFrame()
  for response in responses:
    temp_df = json_to_dataframe(response)
    outputDf = pd.concat([outputDf,temp_df],ignore_index=True)
  return outputDf

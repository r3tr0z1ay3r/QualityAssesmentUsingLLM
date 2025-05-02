from dotenv import load_dotenv
import pandas as pd
import os
import groq

load_dotenv()
api_key = os.getenv('Groq_LLM')

def groq_DeepSeek_chat(message:dict): #Sends API call to GROQ and Returns response
  client = groq(api_key=api_key)
  completion = client.chat.completions.create(
      model="deepseek-r1-distill-qwen-32b",
      messages=[message],
      temperature=0.6,
      max_completion_tokens=4096,
      top_p=0.95,
      #response_format ={'type' : "json_object"},
      stream=False,
      stop=None,
  )
  return completion.choices[0].message

#Function to cleanup response of LLM into format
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
                You are provided with a set of reviews alongside relevant details in JSON format.
        You are instructed to perform the following tasks:

        1. Go through each and every review and in a single word identify the best word to represent the product quality of the review relevant to the product being reviewed. Ensure that this word is not to specific to a single review or product
        2. Identify the overall sentiment behind the review
        3. Add the Identified quality domain and sentiment to the json object under "Quality_Domain" and "Sentiment"
        4. Generate a JSON_RESPONSE containing the updated json object

        DO NOT OUTPUT ANYTHING OTHER THAN THE JSON CONTENT IN PLAIN TEXT WITHOUT MARKDOWN MARKING OR TAGS

        Following is the JSON Format of reviews mentioned
        {chunk_json}
        """
        api_prompt = {"role":"user",
                        "content" : prompt}
        response = groq_DeepSeek_chat(api_prompt)
        cleaned_up_response = response_Cleanup(response)
        responses.append(cleaned_up_response)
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

            1. Go through each and every review and in a single word identify the best word to represent the product quality of the review relevant to the product being reviewed. Ensure that this word is not to specific to a single review or product, Also ensure that negative versions of already specified quality domains should be clubbed together. This is quality domain
            2. Identify the overall sentiment behind the review,classified into either "Positive" and "Negative".
            3. Add the Identified quality domain and sentiment to the json object under "Quality_Domain" and "Sentiment"
            4. Generate a JSON_RESPONSE containing the updated json object

            DO NOT OUTPUT ANYTHING OTHER THAN THE JSON CONTENT , STRICTLY GENERATE ONLY THE JSON CONTENT

            Following is the JSON Format of reviews mentioned
            {chunk_json}
    """
    api_prompt = {"role":"user",
                  "content" : prompt}
    response = groq_DeepSeek_chat(api_prompt)
    cleaned_up_response = response_Cleanup(response)
    responses.append(cleaned_up_response)
  outputDf = pd.DataFrame()
  for response in responses:
    temp_df = json_to_dataframe(response)
    outputDf = pd.concat([outputDf,temp_df],ignore_index=True)
  return outputDf

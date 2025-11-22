import pandas as pd
from groq import Groq
import os
from dotenv import load_dotenv


load_dotenv()
api_key = os.getenv('Groq_LLM')


prompt = """



You are a product analyzer, You are tasked with going through the reviews and identifying the 5 key quality domains that can be assigned to each review which is relevant to the product. 
You are provided with a set of reviews alongside relevant details in JSON format.
        You are instructed to perform the following tasks:

        1. Go through each and every review and in a single word identify the best word to represent the product quality of the review relevant to the product being reviewed. Ensure that this word is not to specific to a single review or product
        2. Identify the overall sentiment behind the review
        3. Add the Identified quality domain and sentiment to the json object under "Quality_Domain" and "Sentiment"
        4. Generate a JSON_RESPONSE containing the updated json object, Ensure just the json formatted string is the only output. It should not be assigned to anything so that It can directly be the string can be directly converted into JSON format, Similar to the input given


        DO NOT OUTPUT ANYTHING OTHER THAN THE JSON CONTENT IN PLAIN TEXT WITHOUT MARKDOWN MARKING OR TAGS

        Following is the JSON Format of reviews mentioned

  {
    "": 0,
    "star": 4.5,
    "Title": "Excellent",
    "Review": "Awesome 😊🤘🏻👍🏻"
  },
  {
    "": 1,
    "star": 5,
    "Title": "Value-for-money",
    "Review": "Good budget phone OS is very clean and performance is not upto the mark."
  },
  {
    "": 2,
    "star": 4,
    "Title": "Could be way better",
    "Review": "Face lock not proper work and voice call not working"
  },
  {
    "": 3,
    "star": 2,
    "Title": "Fabulous!",
    "Review": "Really great product for this price. Battery is really great , design is unique as it should be , cameras are unbeatable, even better than some flagships. The only downside with this phone is an average processor and ufs 2.2 even though ufs 2.2 is a lot more stable than 3.1 , since nothings optimization and its software are the best, i have been using this phone since 7 days and I can say I had never seen a major bug, like the bugs i experienced in oneplus 11"
  },
  {
    "": 4,
    "star": 5,
    "Title": "Really Nice",
    "Review": "Look and design outstanding....."
  },
  {
    "": 5,
    "star": 4,
    "Title": "Value-for-money",
    "Review": "The camera should improve, everything is good"
  },
  {
    "": 6,
    "star": 4,
    "Title": "Good quality product",
    "Review": "Khub bhalo"
  },
  {
    "": 7,
    "star": 4,
    "Title": "Highly recommended",
    "Review": "If anyone can't afford iPhone he should buy this phone. This phone is giving you a premium look at this price range. And this phone can affect the brand value of iPhone. I am totally satisfied to this phone. After using 1 months phone I am writting this review."
  },
  {
    "": 8,
    "star": 5,
    "Title": "Just wow!",
    "Review": "Good product"
  },
  {
    "": 9,
    "star": 5,
    "Title": "Mind-blowing purchase",
    "Review": "Good and friendly phone Highly recommend"
  },
  {
    "": 10,
    "star": 4.5,
    "Title": "Fabulous!",
    "Review": "Nice product"
  },
  {
    "": 11,
    "star": 5,
    "Title": "Perfect product!",
    "Review": "Good"
  },
  {
    "": 12,
    "star": 5,
    "Title": "Waste of money!",
    "Review": "Please Don't purchase this phone Battery performance is too bad From 100 to 20% after 6-7hours of moderate useBetter go for other phones"
  },
  {
    "": 13,
    "star": 1,
    "Title": "Super!",
    "Review": "The phone is very well shaped. The photos are coming out great. The battery backup is nice"
  },
  {
    "": 14,
    "star": 5,
    "Title": "Terrific purchase",
    "Review": "Very nice"
  },
  {
    "": 15,
    "star": 5,
    "Title": "Horrible",
    "Review": "Not a good phone as per expected...."
  },
  {
    "": 16,
    "star": 1,
    "Title": "Classy product",
    "Review": "Everything about this phone feels so good. Specially the UI. The design of the phone is so futuristic."
  },
  {
    "": 17,
    "star": 5,
    "Title": "Worth every penny",
    "Review": "Best android experience ever, Nice buy! Worth it"
  },
  {
    "": 18,
    "star": 5,
    "Title": "Pretty good",
    "Review": "Good"
  },
  {
    "": 19,
    "star": 4,
    "Title": "Worthless",
    "Review": "Very poor call quality Automatic disconnect"
  },
  {
    "": 20,
    "star": 4.5,
    "Title": "Fabulous!",
    "Review": "Good"
  },
  {
    "": 21,
    "star": 5,
    "Title": "Worst experience ever!",
    "Review": "Nothing is really nothing performance 👍 camera very poor quality and over heating issue very disappoint for nothing 3a pro guys don't buy this product wst of money and nothing can't taken return policy it's very disgusting"
  },
  {
    "": 22,
    "star": 1,
    "Title": "Classy product",
    "Review": "Nice"
  },
  {
    "": 23,
    "star": 5,
    "Title": "Just wow!",
    "Review": "Very good"
  },
  {
    "": 24,
    "star": 5,
    "Title": "Highly recommended",
    "Review": "wow but ik"
  },
  {
    "": 25,
    "star": 5,
    "Title": "Brilliant",
    "Review": "Great overall phone👍"
  },
  {
    "": 26,
    "star": 5,
    "Title": "Very Good",
    "Review": "Best phone and I like this brand .. Performance is good"
  },
  {
    "": 27,
    "star": 4,
    "Title": "Fabulous!",
    "Review": "The camera was nice ,the design was superb but worked on battery and software but overall it's an amazing phone"
  },
  {
    "": 28,
    "star": 5,
    "Title": "Simply awesome",
    "Review": "Great flagship smartphone.Reviewing after 3 days using.Build quality is awesome. In hand feel is ultimate.Thank you flipkart"
  },
  {
    "": 29,
    "star": 5,
    "Title": "Horrible",
    "Review": "Poor battery life, not worth this price 😞😞😞 unsatisfied with 3a pro"
  },
  {
    "": 30,
    "star": 4.5,
    "Title": "Fabulous!",
    "Review": "awesome one"
  },
  {
    "": 31,
    "star": 5,
    "Title": "Awesome",
    "Review": "Awesome product Pretty satisfied.Display 9/10Ui experience 10/10,Camera 9/10,Battery 8/10Still some bug fixes need will be solved by updates I feel.Shared some samples of photos.Juz Go for it.Thank you"
  },
  {
    "": 32,
    "star": 5,
    "Title": "Awesome",
    "Review": "In this segment s23 fe is too good"
  },
  {
    "": 33,
    "star": 5,
    "Title": "Wonderful",
    "Review": "Value for money"
  },
  {
    "": 34,
    "star": 5,
    "Title": "Terrific",
    "Review": "Wow"
  },
  {
    "": 35,
    "star": 5,
    "Title": "Worth the money",
    "Review": "Everything was super but smallthing is Mobile getting heat"
  },
  {
    "": 36,
    "star": 4,
    "Title": "Value-for-money",
    "Review": "The design of the mobile does not look good, the mobile hangs too, the battery is good, the performance is also good, if you are buying a mobile for the camera then definitely buy this, but the design is absolutely rubbish"
  },
  {
    "": 37,
    "star": 4,
    "Title": "Good",
    "Review": "Good  best phone👍👍👍👍"
  },
  {
    "": 38,
    "star": 3,
    "Title": "Worth every penny",
    "Review": "Nice phone👍"
  },
  {
    "": 39,
    "star": 5,
    "Title": "Nice product",
    "Review": "Phone good looking good performance also good"
  },
  {
    "": 40,
    "star": 4.5,
    "Title": "Wonderful",
    "Review": "Improve this phone's battery and all thing is good battery backup is moderate."
  },
  {
    "": 41,
    "star": 4,
    "Title": "Fabulous!",
    "Review": "I like the feel of the phone in my palm.The camera is good, but can be improved further."
  },
  {
    "": 42,
    "star": 5,
    "Title": "Simply awesome",
    "Review": "The product is overall good and the dislike part is the weight of the product."
  },
  {
    "": 43,
    "star": 5,
    "Title": "Delightful",
    "Review": "Ok Product at this price range"
  },
  {
    "": 44,
    "star": 4,
    "Title": "Wonderful",
    "Review": "Nice phone, look are very good"
  },
  {
    "": 45,
    "star": 5,
    "Title": "Good quality product",
    "Review": "Love it 😍"
  },
  {
    "": 46,
    "star": 4,
    "Title": "Fabulous!",
    "Review": "Camera Superb- 9/10Battery 5000mah, but perform well 8/10Display Good 8/10Ui is super clean,feels like butter no lag ,no glitter 10/10Gaming for moderate users like 3-4 hours, If u want a super clean decent use phone ,with smooth performance, superb camera then go for it,"
  },
  {
    "": 47,
    "star": 5,
    "Title": "Wonderful",
    "Review": "Ok 👌"
  },
  {
    "": 48,
    "star": 4,
    "Title": "Classy product",
    "Review": "It's  a very worth of its price good one just be careful with camera handle with care but the phone weight is more i feel."
  },
  {
    "": 49,
    "star": 5,
    "Title": "Awesome",
    "Review": "Better experience. Camera improvement, advance technology 🥳"
  }

"""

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


api_prompt = {"role":"user",
                "content" : prompt}
response = llama_3_70b_versatile(api_prompt)
jsonification = response.content
print(jsonification)
jsonification = pd.read_json(jsonification[1:-2],lines= True)

print(jsonification)
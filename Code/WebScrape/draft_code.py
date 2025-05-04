import pandas as pd
import requests
from bs4 import BeautifulSoup
class Webscrape:
    def star_scrape(self,soup):
        star_arr = []
        star_rating = soup.find_all(class_='XQDdHH')
        for i in star_rating:
            star_arr.append(i.text.strip())
            print(i.text.strip())
        return star_arr
    def review_title_scrape(self,soup):
        review_title_arr = []
        review_title = soup.find_all('p', class_='z9E0IG')
        for i in review_title:
            stripped_title = (i.text.strip())
            review_title_arr.append(stripped_title)
        print(review_title_arr)
        return review_title_arr

    def review_content_scrape(self,soup):
        review_content_list = []
        review_content = soup.find_all(class_='ZmyHeo')
        #print(review_content)
        for i in review_content:
            cleaned_text = i.text.strip()[0:-9]
            review_content_list.append(cleaned_text)    
        return review_content_list

    def wrap_to_dataframe(self,star:list,review_title:list,review_content:list,output_Df):
        for star, title, review_text in zip(star, review_title, review_content):
            output_Df = output_Df._append({"star":star,
                                    "Title":title,
                                    "Review":review_text},ignore_index=True)
        return output_Df

    def flipkart_scrape_50(self,main_url):
        print(main_url)
        page_num = 5
        outputDF = pd.DataFrame(columns=['star','Title','Review'])
        for page in range(1,page_num+1):
            url = f'{main_url}&page={page}&sortOrder=MOST_RECENT&certifiedBuyer=true'
            response = requests.get(url)
            soup = BeautifulSoup(response.text,'html.parser')

            curr_star = self.star_scrape(soup)
            curr_title = self.review_title_scrape(soup)
            curr_content = self.review_content_scrape(soup)
            print(f"Finshed scraping page{page}")
            outputDF = self.wrap_to_dataframe(star=curr_star,review_title=curr_title,review_content=curr_content,output_Df=outputDF)

        return outputDF

if __name__ == "__main__":
    main_url = "https://www.flipkart.com/nothing-phone-3a-pro-black-256-gb/product-reviews/itm04daaef6652d4?pid=MOBH8G3PUAQERBYU&lid=LSTMOBH8G3PUAQERBYUF6040H&marketplace=FLIPKART"
    obj = Webscrape()
    final_output = obj.flipkart_scrape_50(main_url)
    print(final_output)
    final_output.to_csv('Code/WebScrape/test_data/test_Phone3a.csv')
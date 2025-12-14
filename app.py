import requests
from bs4 import BeautifulSoup
import csv
import os # **تمت إضافة هذا السطر لاستيراد وحدة نظام التشغيل**

date= input("Please enter a date in the following format month/day/year: ")
page = requests.get (f"https://www.yallakora.com/match-center?date={date}")

def main(page):
    src= page.content
    soup=BeautifulSoup(src, "lxml")
    matches_details=[]
    
    championships= soup.find_all("div", {'class': 'matchCard'})
    
    def get_match_info(championships):
        # ... (بقية الدالة get_match_info لم تتغير) ...
        championship_title=championships.contents[1].find("h2").text.strip()
        all_matches= championships.contents[3].find_all("div", {'class': 'item finish liItem'})
        num_matches=len(all_matches)
        
        for i in range(num_matches):
            team_A=all_matches[i].find("div",{'class': 'teamA'}).text.strip()
            team_B=all_matches[i].find("div",{'class': 'teamB'}).text.strip()
            
            match_result=all_matches[i].find("div",{ 'class': 'MResult'}).find_all('span', {'class': 'score'})
            score=f"{match_result[0].text.strip()} - {match_result[1].text.strip()}"
            
            match_time=all_matches[i].find("div",{ 'class': 'MResult'}).find('span', {'class': 'time'}).text.strip()
            
            matches_details.append({"نوع البطوله":championship_title, "الفريق الاول":team_A, "الفريق الثاني":team_B, "معاد المباره":match_time, "النتيجه":score})
            
            
            
            
        
        
        
        
        
        
    for i in range(len(championships)):
        get_match_info(championships[i])
            
    keys= matches_details[0].keys()
    
    # **المنطقة التي تم تعديلها (الأصل كان السطر 51):**
    output_dir = 'documents/yallakora'
    # إنشاء الأدلة إذا لم تكن موجودة. **makedirs** تنشئ الدلائل الفرعية recursively.
    os.makedirs(output_dir, exist_ok=True) 
    output_filepath = os.path.join(output_dir, 'matches-details.csv')
    
    with open(output_filepath,'w', encoding='utf-8') as output_file: # أضفت encoding='utf-8' لدعم اللغة العربية
        dict_writer=csv.DictWriter(output_file, keys)
        dict_writer.writeheader()
        dict_writer.writerows(matches_details)
        print("file created")
    
    # 
    
    


main(page)
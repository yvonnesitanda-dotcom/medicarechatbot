import pandas as pd

#Load your data into a a dataframe
df = pd.read_csv("medicare_data.csv")
#print(df)

print("Healthbot : Hello there , I am your Health Assistance bot. Ask me about any of your symptoms")

while True:
    # 1.get the user in put and store the same into a variable
    user_text = input("\n You :").lower()

   
   # print ("user enteries : " , user_text)
    #break

 # 2. Check if the user want to exit 
    if user_text == "quit":
        print ("Healthbot: Goodbye! Nice to be of service to you . Stay Healthy.")
        break

    # Create a variable that will store the details structured in the csv file
    found_answer = False

    # come up with a loop that loops through the entire data frame created before
    for index , row in df.iterrows():
        # clean up th the keywords from the CSV row
        keywords_list= str (row ['Keyword']).split (',')

        #  Below we check every keyword in that given row(Keywords)
        for word in keywords_list:
            clean_word = word.strip().lower()
            print ()

            #if the keyword is inside of the user's sentence
            if clean_word in user_text:
                print("Healthbot:",row["Response"])
                found_answer = True
                break # Stop looking at other keywords

        if found_answer:
            break # stop looking at other answers since we already found a match  

        #4. If we went through the entire / whole CSV file and never found any match of the keywords
        #we need to display a message

    if not found_answer: 
     print("Healthbot : Sorry , i dont know that one , Try asking for something else.")
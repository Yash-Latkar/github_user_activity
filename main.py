import requests

# Function to get response from GitHub
# url = https://api.github.com/users/<username>/events
def get_info(username):
    url = f"https://api.github.com/users/{username}/events"
    response = requests.get(url)
    if response.status_code == 200: # if successfully accessible
        return response.json() # returns a list of dictionaries
    else: # else print error along with status code
        print(f"Failed to retrieve data {response.status_code}")

# Taking user input
username = input("Enter GitHub username: ")
user_info = get_info(username)

# checking if user info exists
if user_info:
    # dictionary that contains type of event and number of occurences of said event
    accoount_info = {}

    for dictionary in user_info:
        if dictionary["type"] in accoount_info: # already existing in account_info
            accoount_info[dictionary["type"]] += 1
        else: # appending to account_info
            accoount_info.update({dictionary["type"]: 1})

    print(accoount_info)

# if user info does not exists
else:
    print("Invalid username!")

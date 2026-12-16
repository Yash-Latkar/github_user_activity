import requests

# Function to get response from GitHub
# url = https://api.github.com/users/<username>/events
def fetch_user_events(username):
    url = f"https://api.github.com/users/{username}/events"
    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200: # if successfully accessible
            return response.json() # returns a list of dictionaries

        elif response.status_code == 404:
            print("Error: GitHub username not found.")

        elif response.status_code == 403:
            print("Error: API rate limit exceeded or access forbidden.")

        else: # else print error along with status code
            print(f"Failed to retrieve data {response.status_code}.")

    except requests.exceptions.Timeout:
        print("Error: Request timed out.")

    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect. Check your internet connection.")

    except requests.exceptions.RequestException as e:
        print(f"Request error: {e}")

    return None

def display_activity(events):
    # event that contains name and number of times a commit is done
    push_counts = {}

    # looping over dictionaries in a list of dictionaries
    for event in events:
        if event["type"] == "PushEvent":
            # If repo exists in event increase it's commit count
            if event["repo"]["name"] in push_counts:
                push_counts[event["repo"]["name"]] += 1
            # If repo doesn't exist initialize it to one
            else:
                push_counts.update({event["repo"]["name"]: 1})

        # When an issue is opened
        elif event["type"] == "IssuesEvent" and event["payload"]["action"] == "opened":
            issue_repo_name = event["repo"]["name"]
            print(f"Opened a new issue in {issue_repo_name}")

        # When a repo is starred it is stored as 'WatchEvent' type
        elif event["type"] == "WatchEvent" and event["payload"]["action"] == "started":
            starred_repo = event["repo"]["name"]
            print(f"Starred {starred_repo}")

        else:
            continue

    # Printing number of commits and name of repo
    for key, value in push_counts.items():
        print(f"Pushed to {key} {value} times")


def main():
    # Taking user input
    username = input("Enter GitHub username: ")
    events = fetch_user_events(username)

    # checking if user info exists
    if events:
        display_activity(events)
    # if user info does not exists
    else:
        print("Invalid username!")

if __name__ == "__main__":
    main()

import requests
import random
random1 = random.randint(1,30)
url = f"https://dummyjson.com/posts/{random1}"
response = requests.get(url)
data = response.json()


def see_post():
    while True:
        start = input("Do you wanna see a post?(y/n): ")

        if start == "y":
            print(f"ID:{data['id']}")
            print(f"body:{data['title']}")
            print(f"title:{data['body']}")
            break
        elif start == "n":
            print("okay")
            break
        else:
            print("Enter a valid input")
see_post()

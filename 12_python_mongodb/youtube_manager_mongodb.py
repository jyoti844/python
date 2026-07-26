from pymongo import MongoClient
from bson import ObjectId

client = MongoClient("mongodb+srv://python123:python123@clustor0.qobp6vc.mongodb.net/")


 #Not a good practice to hardcode credentials in the code. It's better to use environment variables or a configuration file to store sensitive information like database credentials.

db = client["ytmanager"]
video_collection = db["videos"]

print(video_collection)

def add_videos(name, time):
    video = {"name": name, "time": time}
    video_collection.insert_one(video)

def list_videos():
    videos = video_collection.find()
    for video in videos:
        print(f"ID: {video['_id']}, Name: {video['name']}, Time: {video['time']}")

def update_videos(video_id, new_name, new_time):
    result = video_collection.update_one(
        {"_id": ObjectId(video_id)},
        {"$set": {"name": new_name, "time": new_time}}
    )
    #TODO: DEBUG THIS VIDEO_ID PROBLEM (OBJECTID("_id") vs "id")

    if result.matched_count > 0:
        print("Updated successfully")
    else:
        print("Video not found")

def delete_videos(video_id):
    video_collection.delete_one({"_id": ObjectId(video_id)})

def main():
   while True:
       print("\n Youtube Manager App ")
       print("1. List Videos ")
       print("2. Add Videos ")
       print("3. Update Videos ")
       print("4. Delete Videos ")
       print("5. exit app ")

       choice = input("Enter your choice : ")

       if choice == '1':
           list_videos()  
       elif choice == '2':
           name = input("Enter the video name : ")
           time = input("Enter the video time : ")
           add_videos(name, time)
       elif choice == '3':
           video_id = input("Enter video ID to update : ")
           name = input("Enter the video name : ")
           time = input("Enter the video time : ")
           update_videos(video_id, name, time)
       elif choice == '4':
           video_id = input("Enter video ID to delete : ")
           delete_videos(video_id)
       elif choice == '5':
           break
       else:
           print("Invalid Choice")

if __name__ == "__main__":
    main()
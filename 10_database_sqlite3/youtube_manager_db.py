import sqlite3


conn = sqlite3.connect("youtube_videos.db")  #object

cursor = conn.cursor()  #further object

cursor.execute(''' 
      CREATE TABLE IF NOT EXISTS videos (
               id INTEGER PRIMARY KEY,
               name TEXT NOT NULL,
               time TEXT NOT NULL
               )
''')

def  list_videos():
    cursor.execute("SELECT * FROM videos") 
    for row in cursor.fetchall():
       print(row)


def Add_videos(name, time):
    cursor.execute("INSERT INTO videos (name, time) VALUES (?, ?)",(name, time))
    conn.commit()

def update_videos(video_id, new_name, new_time):
   cursor.execute("UPDATE video SET name = ?, time = ? WHERE id = ? ",(new_name, new_time, video_id))
   conn.commit()

def  delete_videos(video_id):
   cursor.execute("DELETE FROM videos WHERE id = ? ",(video_id,))
   conn.commit()


def main():
        while True:
          print("\n YOUTUBE MANAGER APP WITH DB ")
          print("1. List Videos ")
          print("2. Add Videos ")
          print("3. Update Videos ")
          print("4. Delete Videos ")
          print("5. exit app ")
          choice = input("Enter your choice : ")


          match choice:
              case '1':
                list_videos()
              case '2':
                name = input("Enter the video name : ")
                time = input("Enter the video time : ")
                Add_videos(name, time)
              case '3':
                video_id = input("Enter video ID to update : ")
                name = input("Enter the video name : ")
                time = input("Enter the video time : ")
                update_videos(video_id,name,time)
              case '4':
                video_id = input("Enter video ID to update : ")
                delete_videos(video_id)
              case '5':
                break
              case _:
                print("Invalid Choice")
 
        conn.close()


if __name__ == "__main__":
  main()
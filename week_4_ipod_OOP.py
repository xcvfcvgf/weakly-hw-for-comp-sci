class Ipod:

    def __init__(self):
      users_name = str(input("Please enter your name/ user name"))
      self.name = users_name
      self.filename = users_name + "_playlist.txt"

      try:
          with open(self.filename, "r") as file:
              self.playlist = file.readlines()
  
      except FileNotFoundError:
          self.playlist = []
          with open(self.filename, "w") as file:
              pass


    def loading(self):
        print("Turning on")
        print("Loading...")
        print("Hello," + self.name )
        print("hope you are ready to listen to some music!")
        print("Loading...")

    def main_page(self):
        answer = str(input("What would you like to do now? Load a file, display playlist, remove a song, shuffle your playlist, see how many songs you have in your playlist, or check if your playist is empty?"))
        if answer.lower == "load a file":
            self.load_a_file()
        elif answer.lower == "display playlist":
            self.display_playlist()
        elif answer.lower == "remove a song":
            self.remove_a_song()
        elif answer.lower == "shuffle your playlist" or "shuffle my playlist":
            self.shuffle_songs()
        elif answer.lower == "see how many songs you have in your playlist" or "see how many songs I have in my playlist" or "see how many songs I have":
            self.calc_number_of_songs()
        elif answer.lower == "check if your playist is empty" or "check if my playist is empty" or "check if playist is empty":
            self.empty()
        else:
            print("Invalid answer. Please restart and answer one of the options")
        
    def back_to_homepage(self):
            answer = str(input("would you like to load some new songs. Please answer yes or no"))
            if answer.lower == "yes":
                self.loading()
            elif answer.lower == "no":
                ans = str(input("oh, ok. Would like to go back to the homepage?"))
                if ans.lower == "yes":
                    self.main_page()
                elif ans.lower == "no":
                    print("kbye")
                else:
                    print("Invalid answer. Please enter yes or no")
            else:
                print("Invalid answer. Please enter yes or no")
    
    def load_a_file(self):
        song_name = input("Write the name of the song which you would like to load into your playlist")
        
        if song_name in self.playlist:
            print("This song is already in the playlist")
        else:
            self.playlist.append() = str(song_name)


        print("Your new playlist:")
        print(self.playlist)

    def display_playlist(self):
        print("Your plylist:")
        print(self.playlist)
        self.back_to_homepage()

    def remove_a_song(self):
        song_name = input("Write the name of the song which you would like to remove from your playlist")
        if song_name in self.playlist:
            self.playlist.remove(song_name)
        else:
            print("Sorry... your song was not found")
        self.back_to_homepage()

    def shuffle_songs(self):
        import random
        random.shuffle(self.playlist)
        print(self.playlist)
        self.back_to_homepage()

    def calc_number_of_songs(self):
        n = len(self.playlist)

        print("Your playlist contains" + n + "songs in it")
        self.back_to_homepage()

    def empty(self):
        if self.playlist.isEmpty():
            print("You playlist is empty")
            self.back_to_homepage()



    
    
            
                

       

    
    

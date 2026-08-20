from pathlib import Path
import shutil
import utils

def organize_folder(folder):
    for file in folder.iterdir():
        if file.is_file():
            extension = utils.get_extension(file)
            category = utils.get_category(extension)
            print(file.name, "->", category)    

            destination_folder = folder / category
            destination_folder.mkdir(exist_ok = True)
            new_path = utils.get_unique_path(destination_folder/file.name)
            shutil.move(file , new_path)


            


            
      

        



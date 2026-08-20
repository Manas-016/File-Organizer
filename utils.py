from config import file_categories as fc


def get_extension(file):
    extension = file.suffix.lower()
    return extension

        
def get_category(extension):
    for category in fc.keys():
        if extension in fc[category]:
            return category
        
    return "Others"
         

def get_unique_path(path):
    if not path.exists():
        return path
    else:
        counter = 1
        init_name = path.stem
        ext = path.suffix
        new_name = init_name + "_" + str(counter) + ext
        parent_dir = path.parent
        new_path = parent_dir / new_name
        while new_path.exists():
            counter += 1
            new_name = init_name + "_" + str(counter) + ext
            new_path = parent_dir / new_name
        return new_path

    

    


       


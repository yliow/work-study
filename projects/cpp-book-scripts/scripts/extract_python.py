import os

def extract_python(dir_, chap, number):
  return

#constants
begin = r'\begin{python}'
end = r'\end{python}'

#directory access
dir_ = os.getcwd()

#set working notes dir
dir_ = dir_[:dir_.rfind('projects')] + 'courses/cpp-book/notes'

# chapters = dir_ + '/chapters/'

write_dir = dir_ + '/temp/'

chap_list = os.listdir(write_dir)

if not os.path.exists(write_dir):
  print("making temp dir at %s\n" % write_dir)
  os.system("mkdir %s" % write_dir)

for chap in chap_list:
  

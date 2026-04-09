#!/usr/bin/env python
# coding: utf-8

# In[1]:


import os

folder_name = "lab_data"

if not os.path.exists(folder_name):
    os.mkdir(folder_name)
    print("Folder created")
else:
    print("Folder already exists")


# In[2]:


subfolders = ["input", "output", "logs"]

for sub in subfolders:
    path = os.path.join("lab_data", sub)
    if not os.path.exists(path):
        os.mkdir(path)


# In[3]:


base_path = "lab_data"

for item in os.listdir(base_path):
    full_path = os.path.join(base_path, item)
    
    if os.path.isfile(full_path):
        print(f"{item} is a file")
    elif os.path.isdir(full_path):
        print(f"{item} is a directory")


# In[4]:


old_name = os.path.join("lab_data", "logs")
new_name = os.path.join("lab_data", "history")

if os.path.exists(old_name):
    os.rename(old_name, new_name)


# In[7]:


file_path = os.path.join("lab_data", "input", "notes.txt")

with open(file_path, "w") as f:
    f.write("Line 1\n")
    f.write("Line 2\n")
    f.write("Line 3\n")
    f.write("Line 4\n")
    f.write("Line 5\n")


# In[8]:


with open(file_path, "r") as f:
    lines = f.readlines()
    print("Total lines:", len(lines))


# In[9]:


source = os.path.join("lab_data", "input", "notes.txt")
destination = os.path.join("lab_data", "output", "summary.txt")

with open(source, "r") as src, open(destination, "w") as dest:
    dest.write(src.read())


# In[16]:


pip install pyfiglet


# In[17]:


from pyfiglet import figlet_format
import os

# إنشاء النص
text = figlet_format("Soba")

# تحديد المسار
output_path = os.path.join("lab_data", "output", "ascii_art.txt")

# التأكد أن المجلد موجود
os.makedirs(os.path.dirname(output_path), exist_ok=True)

# الكتابة في الملف
with open(output_path, "w") as f:
    f.write(text)

# الطباعة
print(text)


# In[18]:


import os

folder_to_delete = os.path.join("lab_data", "history")

if os.path.exists(folder_to_delete):
    os.rmdir(folder_to_delete)
    print("Folder deleted")
else:
    print("Folder not found")


# In[ ]:





import os

print(os.getcwd())

if not os.path.exists('Python_OS_Lab'):
    print("the 'Python_OS_Lab' doesn't exist")
    os.mkdir('Python_OS_Lab')
    print("'Python_OS_Lab' was create")
else:
    print('folder already exists, skipping creation.')
    
os.chdir('Python_OS_Lab')
print('the directory was change')

print(os.getcwd())

for i in range(1,6):
    name = f'data_{i}.txt'
    with open(name, 'w') as file:
        pass
    print(f"the empty file number {i} was created.")

for item in os.listdir('.'):
   full_paths = os.path.abspath(item)
   size = os.path.getsize(full_paths)
   print(full_paths, size)
   
os.rename('data_5.txt', 'final_report.txt')
print("the name of file 'data_5.txt' was change to 'final_report.txt'")

print(os.listdir())

for item in os.listdir('.'):
    if os.path.isfile(item):
        os.remove(item)
        print(f'the file {item} was delete')
    else:
        os.removedirs(item)
        print(f'the file {item} was delete')
        
        
os.chdir('..')
print('changed the current location')

os.removedirs('Python_OS_Lab')
print('the directory was delete')
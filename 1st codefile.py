#!/usr/bin/env python
# coding: utf-8

# In[2]:


#integer
x=1
type(x)


# In[1]:


#float
x=1.0
type(x)


# In[4]:


#boolean
b1=True
b2=False
type(b1)


# In[5]:


#string
name1='swikruti'
type(name1)


# In[6]:


x=1.0-2.0j
type(x)


# In[7]:


print(x)


# In[8]:


print(x.real,x.imag)


# In[1]:


tenth=10
two=2
two


# In[2]:


tenth=10
two=2
print(tenth)
two


# In[3]:


ten=10
ten


# In[4]:


ten='ten'
ten


# In[5]:


'Day'+'1'


# In[6]:


'Day'+str(1)


# In[7]:


True and True


# In[8]:


True or False


# In[9]:


not True


# In[10]:


not False


# In[11]:


True is True


# In[12]:


True is False


# In[14]:


'a' is 'a'


# In[15]:


i=3
if i<3:
    print('less than 3')
elif i<5:
    print('less than 5')
else:
    print('5 or more')


# In[16]:


l=['a','b','c']
l


# In[17]:


l=['a', 6]


# In[18]:


l2=l
l2


# In[19]:


list('abcdef')


# In[22]:


l=[1,2]
l.append('b')
l.append('c')
l.insert(1, 56)
print(l)


# In[3]:


numbers=[6,5,3,8,4,2,5,4,9]
sum=0
for val in numbers:
    sum= sum+val
    print("The sum is",sum)
    sum


# In[4]:


digits =[0,1,5]
for i in digits:
    print(i)
else:
    print("No items left.")


# In[7]:


n = int(input("enter n:"))
sum = 0
i = 1
while i<= n:
    sum=sum+1
    i=i+1
    print("The sum is", sum)


# In[8]:


print(range(10))


# In[9]:


print(list(range(10)))


# In[10]:


print(list(range(2,8)))


# In[11]:


print(list(range(2,20,5)))


# In[14]:


genre=['pop','rock','jazz','sapna']
for i in range(len(genre)):
    print("I like", genre[i])


# In[22]:


for val in "HARSHITHA":
    if val == "I":
        break
    print(val)
    
print("The end")


# In[23]:


for val in "HARSHITHA":
    if val == "I":
        continue
    print(val)
    
print("The end")


# In[24]:


name=input("What is your name?\n")
type(name)


# In[25]:


age=input("What is your age?")
print("your age is:",age)
type(age)


# In[26]:


name=input("What is your name?")
print("it was nice talking you" + name + "!")
age= input("Enter your age?")
print("Hey,you are already "+ age + "years old, " + name + "!")
      


# In[ ]:





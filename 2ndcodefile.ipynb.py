#!/usr/bin/env python
# coding: utf-8

# In[1]:


'hello'


# In[2]:


'This is also a string'


# In[3]:


"String build with double quote"


# In[4]:


"Now i'm ready to use the single code inside a string!"


# In[5]:


'Hello world'


# In[7]:


print('Hello world 1')
'Hello world 2'


# In[2]:


from __future__ import print_function
print ('Hello world')


# In[3]:


len('Hello world')


# In[5]:


s='Hello world'


# In[6]:


s


# In[7]:


print(s)


# In[8]:


s[0]


# In[9]:


s[1]


# In[9]:


s[2]


# In[10]:


s[1:]


# In[11]:


s


# In[12]:


s[:3]


# In[13]:


s[:]


# In[14]:


s[-1]


# In[15]:


s[:-1]


# In[15]:


s[::1]


# In[16]:


s[::2]


# In[17]:


s[::3]


# In[19]:


s[::-1]


# In[20]:


s


# In[21]:


s + ' concatenate me ! '


# In[22]:


s = s + ' concatenate me!'


# In[23]:


print(s)


# In[24]:


s


# In[25]:


letter='z'


# In[26]:


letter*10


# In[27]:


s


# In[28]:


s.upper()


# In[29]:


s.lower()


# In[30]:


s.split()


# In[32]:


s.split('o')


# In[33]:


print(s)
s.count('o')


# In[34]:


s.find('o')


# In[35]:


s.center(40,'z')


# In[37]:


'hello\thi'.expandtabs()


# In[45]:


s= 'hello'


# In[46]:


s.isalnum()


# In[47]:


s.isalpha()


# In[48]:


s.islower()


# In[49]:


s.isspace()


# In[50]:


s.istitle()


# In[53]:


s.isupper()


# In[54]:


s.endswith('o')


# In[55]:


s.split('e')


# In[56]:


s.partition('e')


# In[57]:


s


# In[58]:


my_list=[1,2,3]


# In[60]:


my_list=['A string',23,100.32,'o']
my_list


# In[61]:


len(my_list)


# In[62]:


my_list=['one','two','three',4,5]


# In[63]:


my_list[0]


# In[64]:


my_list[1:]


# In[65]:


my_list[:3]


# In[66]:


my_list +['new item']


# In[67]:


my_list


# In[68]:


my_list=my_list + ['add new item permanetly']


# In[69]:


my_list


# In[70]:


my_list*2


# In[71]:


my_list


# In[72]:


l=[1,2,3]


# In[73]:


l.append('append me !')


# In[74]:


l


# In[75]:


l.pop(0)


# In[76]:


l


# In[77]:


popped_item=l.pop()


# In[78]:


popped_item


# In[79]:


l


# In[80]:


l[100]


# In[81]:


new_list=['a','e','x','b','c']


# In[82]:


new_list


# In[83]:


new_list.reverse()


# In[84]:


new_list


# In[85]:


new_list.sort()


# In[86]:


new_list


# In[87]:


lst_1=[1,2,3]
lst_2=[4,5,6]
lst_3=[7,8,9]
matrix=[lst_1,lst_2,lst_3]


# In[88]:


matrix


# In[89]:


matrix[0]


# In[90]:


matrix[0][0]


# In[91]:


matrix[1][1]


# In[92]:


first_col=[row[0] for row in matrix]


# In[93]:


first_col


# In[94]:


l=[1,2,3]


# In[95]:


l.append(4)
l


# In[96]:


l.count(10)


# In[97]:


l.count(4)


# In[98]:


x=[1,2,3]
x.append([4,5])
print(x)


# In[99]:


x=[1,2,3]
x.extend([4,5])
print(x)


# In[100]:


print(l)
l.index(2)


# In[101]:


l


# In[102]:


l.insert(2,'inserted')


# In[103]:


l


# In[104]:


ele=l.pop()


# In[105]:


l


# In[106]:


ele


# In[107]:


l


# In[108]:


l.remove('inserted')


# In[109]:


l


# In[110]:


l=[1,2,3,4,3]


# In[111]:


l.remove(3)


# In[112]:


l.reverse()


# In[113]:


l


# In[114]:


l.sort()


# In[115]:


l


# In[ ]:





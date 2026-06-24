#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
df=pd.read_csv("C:/Users/Ranjith/Downloads/customer_shopping_behavior.csv")


# In[3]:


df.head(10)


# In[4]:


df.tail(10)


# In[5]:


df.info()


# In[6]:


df.describe(include="all")


# In[7]:


df.isnull().sum()


# In[8]:


df['Review Rating']=df.groupby('Category')['Review Rating'].transform(lambda x:x.fillna(x.median()))


# In[9]:


df.isnull().sum()


# In[10]:


df.columns = [
    'customer_id', 'age', 'gender', 'item_purchased', 'category', 
    'purchase_amount_usd', 'location', 'size', 'color', 'season', 
    'review_rating', 'subscription_status', 'shipping_type', 
    'discount_applied', 'promo_code_used', 'previous_purchases', 
    'payment_method', 'frequency_of_purchases'
]

df=df.rename(columns={'purchase_amount_usd':'purchase_amount'})


# In[11]:


df.columns


# In[12]:


labels=['Young Adult','Adult','Middle-aged','Senior']
df['age_group']=pd.qcut(df['age'],q=4,labels=labels)


# In[13]:


df[['age','age_group']].head(10)


# In[14]:


frequency_mapping = {
    'Weekly': 7,
    'Bi-Weekly': 14,
    'Fortnightly': 14, # Fortnightly and Bi-Weekly both mean every 2 weeks
    'Monthly': 30,
    'Quarterly': 90,
    'Every 3 Months': 90,
    'Annually': 365
}
df['purchase_frequency_days']=df['frequency_of_purchases'].map(frequency_mapping)


# In[15]:


df[['purchase_frequency_days','frequency_of_purchases']].head(10)


# In[16]:


df[['discount_applied','promo_code_used']].head(10)


# In[17]:


(df['discount_applied']==df['promo_code_used']).all()


# In[18]:


df=df.drop('promo_code_used',axis=1)


# In[19]:


df.columns


# In[20]:


pip install psycopg2-binary sqlalchemy


# In[21]:


from sqlalchemy import create_engine
import pandas as pd

# Step 1: Connect to PostgreSQL
# Replace placeholders with your actual details
username = "postgres"        # default user
password = "harinirh"   # ← CHANGE THIS to your PostgreSQL password
host = "localhost"            # if running locally
port = "5432"                 # default PostgreSQL port
database = "customer_behavior"  # the database you created in pgAdmin

# Create engine
engine = create_engine(f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}")

# Step 2: Load DataFrame into PostgreSQL
# Make sure 'df' is already loaded before this step
table_name = "customer"   # choose any table name
df.to_sql(table_name, engine, if_exists="replace", index=False)

print(f"Data successfully loaded into table '{table_name}' in database '{database}'.")


# In[ ]:





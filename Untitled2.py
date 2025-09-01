#!/usr/bin/env python
# coding: utf-8

# In[4]:


from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------------------------------------
# 1. Define your base folder where the raw CSVs are stored
# (Update this to YOUR real folder where the monthly data lives)
BASE_DIR = Path(r"C:\Users\deron\Desktop\Cleaned Divvy_Trips_2019_Q1")

# ---------------------------------------------------------
# 2. Create subfolders for better project organization
RAW_DIR = BASE_DIR / "raw"          # raw datasets (original)
PROCESSED_DIR = BASE_DIR / "processed"  # cleaned datasets
VIZ_DIR = BASE_DIR / "visualizations"  # charts/plots for portfolio

# Make sure folders exist
RAW_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
VIZ_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------
# 3. Load a sample dataset (change filename if needed)
sample_file = RAW_DIR / "Cleaned Divvy_Trips_2019_Q1"
if sample_file.exists():
    df = pd.read_csv(sample_file)
    print("✅ Sample file loaded successfully:", sample_file)
    print(df.head())
else:
    print("⚠️ File not found in:", sample_file)
    print("Please move your raw CSV file(s) into the 'raw' folder.")



# In[ ]:





# In[2]:


import os
print(os.getcwd())



# In[4]:


data = pd.read_csv(r"C:\Users\deron\Downloads\Divvy_Trips_2019_Q1\Divvy_Trips_2019_Q1.csv")





# In[5]:


data = pd.read_csv(r"C:\Users\deron\Downloads\Divvy_Trips_2019_Q1\Divvy_Trips_2019_Q1.csv")
print(data.head())
print(data.info())


# In[6]:


data.drop_duplicates(inplace=True)
data.dropna(inplace=True)


# In[7]:


data['start_time'] = pd.to_datetime(data['start_time'])
data['end_time'] = pd.to_datetime(data['end_time'])


# In[8]:


data['trip_duration'] = (data['end_time'] - data['start_time']).dt.total_seconds()/60


# In[9]:


data = data[data['trip_duration'] > 0]


# In[11]:


import pandas as pd
import os
import glob

# Set folder path where your monthly tripdata CSVs are located
data_path = r"C:\Users\Deronke\Downloads\Divvy_Tripdata"

# Check all files in the folder
all_files = glob.glob(os.path.join(data_path, "*.csv"))
print("Found files:", all_files)

# Load and combine only if files exist
if len(all_files) > 0:
    df_list = [pd.read_csv(file) for file in all_files]
    data = pd.concat(df_list, ignore_index=True)
    print("Combined shape:", data.shape)
    print(data.head())
else:
    print("⚠️ No CSV files found. Please check your folder path or unzip the files.")




# In[19]:


print(data.columns)

import pandas as pd

# Assuming 'data' is your merged dataset from all months

# Step 1: Check for duplicates
print("Before removing duplicates:", data.shape)
data = data.drop_duplicates()
print("After removing duplicates:", data.shape)

# Step 2: Handle missing values
print("Missing values per column:\n", data.isnull().sum())
data = data.dropna()  # simplest approach (optional: could fill instead)

# Step 3: Convert date/time columns to datetime
# Columns are usually named 'started_at' and 'ended_at'
data['start_time'] = pd.to_datetime(data['start_time'])
data['end_time'] = pd.to_datetime(data['end_time'])

# Step 4: Create trip duration (in minutes)
data['ride_length'] = (data['end_time'] - data['start_time']).dt.total_seconds() / 60

# Step 5: Remove trips with negative or zero duration
data = data[data['ride_length'] > 0]

# Step 6: Extract useful time-based features
data['date'] = data['start_time'].dt.date
data['month'] = data['start_time'].dt.month
data['day_of_week'] = data['start_time'].dt.day_name()
data['hour'] = data['start_time'].dt.hour

# Final check
print("Cleaned dataset shape:", data.shape)
print(data.head())


# In[22]:


import matplotlib.pyplot as plt
import seaborn as sns

# Ensure plots look nice
plt.style.use("seaborn-v0_8")
sns.set_palette("Set2")

# Step 1: Compare total rides by rider type
rider_counts = data['usertype'].value_counts()

plt.figure(figsize=(6,4))
sns.barplot(x=rider_counts.index, y=rider_counts.values)
plt.title("Total Rides by Rider Type")
plt.ylabel("Number of Rides")
plt.xlabel("Rider Type")
plt.show()

# Step 2: Average ride length by rider type
avg_ride_length = data.groupby('usertype')['ride_length'].mean()

plt.figure(figsize=(6,4))
sns.barplot(x=avg_ride_length.index, y=avg_ride_length.values)
plt.title("Average Ride Length (minutes) by Rider Type")
plt.ylabel("Ride Length (min)")
plt.xlabel("Rider Type")
plt.show()

# Step 3: Trips by day of week
plt.figure(figsize=(8,5))
sns.countplot(data=data, x="day_of_week", hue="usertype",
              order=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"])
plt.title("Rides by Day of Week")
plt.ylabel("Number of Rides")
plt.xlabel("Day of Week")
plt.legend(title="Rider Type")
plt.show()

# Step 4: Trips by hour of day
plt.figure(figsize=(10,5))
sns.histplot(data=data, x="hour", hue="usertype", multiple="stack", bins=24)
plt.title("Rides by Hour of Day")
plt.xlabel("Hour of Day")
plt.ylabel("Number of Rides")
plt.show()

# Step 5: Monthly trends
monthly_trends = data.groupby(['month','usertype']).size().reset_index(name='ride_count')

plt.figure(figsize=(10,5))
sns.lineplot(data=monthly_trends, x="month", y="ride_count", hue="usertype", marker="o")
plt.title("Monthly Ride Trends")
plt.xlabel("Month")
plt.ylabel("Number of Rides")
plt.show()






# In[23]:


plt.savefig(VIZ_DIR / "Total Rides by Rider Type.png", dpi=300, bbox_inches="tight")
plt.show()
plt.savefig(VIZ_DIR / "Average Ride Length (minutes) by Rider Type.png", dpi=300, bbox_inches="tight")
plt.show()
plt.savefig(VIZ_DIR / "Rides by Day of Week.png", dpi=300, bbox_inches="tight")
plt.show()
plt.savefig(VIZ_DIR / "Rides by Hour of Day.png", dpi=300, bbox_inches="tight")
plt.show()
plt.savefig(VIZ_DIR / "Monthly Ride Trends.png", dpi=300, bbox_inches="tight")
plt.show()


# In[23]:


# Descriptive statistics for ride duration
print(data['ride_length'].describe())


# In[24]:


# Average ride duration by rider type
avg_duration_by_type = data.groupby('usertype')['ride_length'].mean()
print(avg_duration_by_type)


# In[25]:


# Popular ride times
hourly_rides = data.groupby(['hour', 'usertype']).size().unstack()
hourly_rides.plot(kind='bar', stacked=True, figsize=(10,6))
plt.title("Rides by Hour and Rider Type")
plt.xlabel('Hour of Day')
plt.ylabel('Number of Rides')
plt.show()


# In[22]:


plt.savefig(VIZ_DIR / "Rides by Hour and Rider Type.png", dpi=300, bbox_inches="tight")
plt.show()


# In[20]:


import pandas as pd

# Load the cleaned dataset (adjust path if needed)
data = pd.read_csv(r"C:\Users\deron\Downloads\Divvy_Trips_2019_Q1\Divvy_Trips_2019_Q1.csv")

# Convert started_at back to datetime if not already
data['start_time'] = pd.to_datetime(data['start_time'])
data['end_time'] = pd.to_datetime(data['end_time'])

data['month'] = data['start_time'].dt.month

import calendar

# Convert numeric month to month name
data['month_name'] = data['month'].apply(lambda x: calendar.month_abbr[x])

# Reorder months correctly
month_order = list(calendar.month_abbr)[1:]  # ['Jan', 'Feb', ..., 'Dec']

monthly_rides = (
    data.groupby(['month_name', 'usertype'])
    .size()
    .unstack()
    .reindex(month_order)
)
# Create stacked bar chart
ax = monthly_rides.plot(kind='bar', stacked=True, figsize=(12,6), colormap="Set2")

# Title and labels
plt.title("Monthly Ride Frequency by Rider Type", fontsize=14, weight='bold')
plt.xlabel("Month")
plt.ylabel("Number of Rides")

# Legend
plt.legend(title="Rider Type", labels=["user", "type"])

# Rotate x-axis labels for readability
plt.xticks(rotation=45)

# Show plot
plt.show()



# In[21]:


plt.savefig(VIZ_DIR / "Monthly Ride Frequency by Rider Type.png", dpi=300, bbox_inches="tight")
plt.show()


# In[29]:


# Export full cleaned dataset
data.to_csv("Divvy_Trips_2019_Q1.csv", index=False)




# In[ ]:




    


# In[ ]:





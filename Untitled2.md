```python
import os
print(os.getcwd())


```

    C:\Users\deron
    


```python
data = pd.read_csv(r"C:\Users\deron\Downloads\Divvy_Trips_2019_Q1\Divvy_Trips_2019_Q1.csv")




```


```python
data = pd.read_csv(r"C:\Users\deron\Downloads\Divvy_Trips_2019_Q1\Divvy_Trips_2019_Q1.csv")
print(data.head())
print(data.info())

```

        trip_id       start_time         end_time Unnamed: 3 day_of_week  \
    0  21742443  2019-01-01 0:04  2019-01-01 0:11      Valid         Tue   
    1  21742444  2019-01-01 0:08  2019-01-01 0:15      Valid         Tue   
    2  21742445  2019-01-01 0:13  2019-01-01 0:27      Valid         Tue   
    3  21742446  2019-01-01 0:13  2019-01-01 0:43      Valid         Tue   
    4  21742447  2019-01-01 0:14  2019-01-01 0:20      Valid         Tue   
    
           ride_length  bikeid  tripduration Duration Category ValidTrip  \
    0  1900-01-00 0:06    2167         390.0              Long     Valid   
    1  1900-01-00 0:07    4386         441.0              Long     Valid   
    2  1900-01-00 0:13    1524         829.0              Long     Valid   
    3  1900-01-00 0:29     252        1783.0              Long     Valid   
    4  1900-01-00 0:06    1170         364.0              Long     Valid   
    
       from_station_id                    from_station_name  to_station_id  \
    0              199               Wabash Ave & Grand Ave             84   
    1               44               State St & Randolph St            624   
    2               15                 Racine Ave & 18th St            644   
    3              123       California Ave & Milwaukee Ave            176   
    4              173  Mies van der Rohe Way & Chicago Ave             35   
    
                      to_station_name    usertype  gender  birthyear  
    0       Milwaukee Ave & Grand Ave  Subscriber    Male     1989.0  
    1  Dearborn St & Van Buren St (*)  Subscriber  Female     1990.0  
    2   Western Ave & Fillmore St (*)  Subscriber  Female     1994.0  
    3               Clark St & Elm St  Subscriber    Male     1993.0  
    4         Streeter Dr & Grand Ave  Subscriber    Male     1994.0  
    <class 'pandas.core.frame.DataFrame'>
    RangeIndex: 365069 entries, 0 to 365068
    Data columns (total 17 columns):
     #   Column             Non-Null Count   Dtype  
    ---  ------             --------------   -----  
     0   trip_id            365069 non-null  int64  
     1   start_time         365069 non-null  object 
     2   end_time           365069 non-null  object 
     3   Unnamed: 3         365069 non-null  object 
     4   day_of_week        365069 non-null  object 
     5   ride_length        365069 non-null  object 
     6   bikeid             365069 non-null  int64  
     7   tripduration       365069 non-null  float64
     8   Duration Category  365069 non-null  object 
     9   ValidTrip          365069 non-null  object 
     10  from_station_id    365069 non-null  int64  
     11  from_station_name  365069 non-null  object 
     12  to_station_id      365069 non-null  int64  
     13  to_station_name    365069 non-null  object 
     14  usertype           365069 non-null  object 
     15  gender             345358 non-null  object 
     16  birthyear          347046 non-null  float64
    dtypes: float64(2), int64(4), object(11)
    memory usage: 47.3+ MB
    None
    


```python
data.drop_duplicates(inplace=True)
data.dropna(inplace=True)

```


```python
data['start_time'] = pd.to_datetime(data['start_time'])
data['end_time'] = pd.to_datetime(data['end_time'])

```


```python
data['trip_duration'] = (data['end_time'] - data['start_time']).dt.total_seconds()/60

```


```python
data = data[data['trip_duration'] > 0]

```


```python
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



```

    Found files: []
    ⚠️ No CSV files found. Please check your folder path or unzip the files.
    


```python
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

```

    Index(['trip_id', 'start_time', 'end_time', 'Unnamed: 3', 'day_of_week',
           'ride_length', 'bikeid', 'tripduration', 'Duration Category',
           'ValidTrip', 'from_station_id', 'from_station_name', 'to_station_id',
           'to_station_name', 'usertype', 'gender', 'birthyear', 'trip_duration'],
          dtype='object')
    Before removing duplicates: (345357, 18)
    After removing duplicates: (345357, 18)
    Missing values per column:
     trip_id              0
    start_time           0
    end_time             0
    Unnamed: 3           0
    day_of_week          0
    ride_length          0
    bikeid               0
    tripduration         0
    Duration Category    0
    ValidTrip            0
    from_station_id      0
    from_station_name    0
    to_station_id        0
    to_station_name      0
    usertype             0
    gender               0
    birthyear            0
    trip_duration        0
    dtype: int64
    Cleaned dataset shape: (345357, 21)
        trip_id          start_time            end_time Unnamed: 3 day_of_week  \
    0  21742443 2019-01-01 00:04:00 2019-01-01 00:11:00      Valid     Tuesday   
    1  21742444 2019-01-01 00:08:00 2019-01-01 00:15:00      Valid     Tuesday   
    2  21742445 2019-01-01 00:13:00 2019-01-01 00:27:00      Valid     Tuesday   
    3  21742446 2019-01-01 00:13:00 2019-01-01 00:43:00      Valid     Tuesday   
    4  21742447 2019-01-01 00:14:00 2019-01-01 00:20:00      Valid     Tuesday   
    
       ride_length  bikeid  tripduration Duration Category ValidTrip  ...  \
    0          7.0    2167         390.0              Long     Valid  ...   
    1          7.0    4386         441.0              Long     Valid  ...   
    2         14.0    1524         829.0              Long     Valid  ...   
    3         30.0     252        1783.0              Long     Valid  ...   
    4          6.0    1170         364.0              Long     Valid  ...   
    
                         from_station_name to_station_id  \
    0               Wabash Ave & Grand Ave            84   
    1               State St & Randolph St           624   
    2                 Racine Ave & 18th St           644   
    3       California Ave & Milwaukee Ave           176   
    4  Mies van der Rohe Way & Chicago Ave            35   
    
                      to_station_name    usertype  gender birthyear  \
    0       Milwaukee Ave & Grand Ave  Subscriber    Male    1989.0   
    1  Dearborn St & Van Buren St (*)  Subscriber  Female    1990.0   
    2   Western Ave & Fillmore St (*)  Subscriber  Female    1994.0   
    3               Clark St & Elm St  Subscriber    Male    1993.0   
    4         Streeter Dr & Grand Ave  Subscriber    Male    1994.0   
    
       trip_duration        date month  hour  
    0            7.0  2019-01-01     1     0  
    1            7.0  2019-01-01     1     0  
    2           14.0  2019-01-01     1     0  
    3           30.0  2019-01-01     1     0  
    4            6.0  2019-01-01     1     0  
    
    [5 rows x 21 columns]
    


```python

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





```


    
![png](output_9_0.png)
    



    
![png](output_9_1.png)
    



    
![png](output_9_2.png)
    



    
![png](output_9_3.png)
    



    
![png](output_9_4.png)
    



```python
# Descriptive statistics for ride duration
print(data['ride_length'].describe())

```

    count    345357.000000
    mean         14.257649
    std         314.004722
    min           1.000000
    25%           5.000000
    50%           8.000000
    75%          14.000000
    max      101607.000000
    Name: ride_length, dtype: float64
    


```python
# Average ride duration by rider type
avg_duration_by_type = data.groupby('usertype')['ride_length'].mean()
print(avg_duration_by_type)

```

    usertype
    Customer      37.020391
    Subscriber    13.859697
    Name: ride_length, dtype: float64
    


```python
# Popular ride times
hourly_rides = data.groupby(['hour', 'usertype']).size().unstack()
hourly_rides.plot(kind='bar', stacked=True, figsize=(10,6))
plt.title("Rides by Hour and Rider Type")
plt.xlabel('Hour of Day')
plt.ylabel('Number of Rides')
plt.show()

```


    
![png](output_12_0.png)
    



```python
# Ride frequency by month and rider type
monthly_rides = data.groupby(['month', 'usertype']).size().unstack()
ax = monthly_rides.plot(kind='bar', stacked=True, figsize=(10,6))

# Set the title and labels
plt.title("Monthly Ride Frequency by Rider Type")
plt.xlabel('Month')
plt.ylabel('Number of Rides')

# Add the legend with proper labels
plt.legend(title='Rider Type', labels=['user', 'type'])

# Show the plot
plt.show()


```


    
![png](output_13_0.png)
    



```python
# Export full cleaned dataset
data.to_csv("Divvy_Trips_2019_Q1.csv", index=False)



```


```python

```

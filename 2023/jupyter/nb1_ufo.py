#!/usr/bin/env python
# coding: utf-8

# # UFO Sightings
#
# _Where should we go to maximize our chances of a UFO Sighting?_
#
#
# Original data available from [Kaggle.com](https://www.kaggle.com/datasets/NUFORC/ufo-sightings)

# In[1]:


import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


# A real data analysis project requires a lot of investigation and looking for complex patterns.
#
# We are going to look at the UFO data set from Kaggle, and try to figure out where we should go if we want to the highest chance of meeting. I mean, we cannot all wait until [April 5 2063 in Bozeman, Montana](https://en.wikipedia.org/wiki/Vulcan_(Star_Trek)#:~:text=On%20April%205%2C%202063%2C%20Vulcans,s%20first%20warp%2Dcapable%20starship.)!
#
#

# ## Load and format the data

# In[2]:


ufo_df = pd.read_csv("datasets/ufo.csv")
ufo_df["datetime"] = pd.to_datetime(ufo_df["datetime"].str.replace("24:00", "0:00"))
ufo_df["date posted"] = pd.to_datetime(ufo_df["date posted"])
ufo_df.columns = [c.strip() for c in ufo_df.columns]
ufo_df["latitude"] = pd.to_numeric(ufo_df["latitude"], errors="coerce")
ufo_df["longitude"] = pd.to_numeric(ufo_df["longitude"], errors="coerce")

ufo_df.head()


# ## Are UFO sightings increasing or decreasing? Let's find out!

# In[3]:


ufo_df.set_index("datetime").resample("Q")["shape"].count().plot()
plt.ylabel("Number of sightings")
plt.xlabel("")
plt.title("Number of sightings against time");


# They are definitely increasing against time!

# ## Where are the UFO sighting hotspots?

# In[4]:


sns.scatterplot(data=ufo_df, x="longitude", y="latitude");


# We can use some libraries that will plot this on a world map, but we can see the overall shape already! We see that North America, Europe, Australian, New Zealand, South Africa, and India are well visited.
#
# We can see which countries are most visited:

# In[5]:


ufo_df["country"].value_counts(normalize=True, dropna=False).reset_index()


# Or more visually

# In[6]:


ufo_df["country"].value_counts(normalize=True, dropna=False).to_frame().T.plot(
    kind="barh", stacked=True, rot=90, figsize=(12, 5)
)
plt.xlim(0, 1)
plt.margins(y=0)
plt.legend(bbox_to_anchor=(1.04, 1), loc="upper left")
plt.gca().xaxis.set_major_formatter(plt.FuncFormatter("{:.0%}".format))


# We can see that there are a lot of countries missing. New Zealand is obvious on the map, but isn't listed as as country on the list!
#
# We see that regardless of where the missing countries belong to, the country with the most sightings is the US. However, the US is absolutely huge, compared to say Belguim. If we were trying to maximize our chance of seeing a UFO, we should look for the area with the highest concentration of sightings.
#
# Let's look within 1 degree (that is 0.5 degrees either side) and find the point with the most sightings within 1 square degree. At the equator, 1 sq degree is 111 km by 111 km

# In[7]:


def num_rows_in_window(
    longitude: float, latitude: float, df: pd.DataFrame, window_size_in_deg: float = 1.0
) -> int:
    """Finds the densest spot.

    Is a simplifed example, as it works in square degrees. The size of a square degree changes
    as you move North or South. A more correct version would use distance, and correct for the
    latitude.

    Also doesn't correctly capture points within 1 degree of
    - the 180 degree longitude (near the dateline)
    - within 1 degree of the poles
    due to wrapping effect. Sightings are low in these places, so the effect on the outcome
    is minimal
    """
    min_lat, max_lat = (
        latitude - window_size_in_deg / 2,
        latitude + window_size_in_deg / 2,
    )
    min_long, max_long = (
        longitude - window_size_in_deg / 2,
        longitude + window_size_in_deg / 2,
    )

    mask = df["longitude"] >= min_long
    mask &= df["longitude"] <= max_long
    mask &= df["latitude"] >= min_lat
    mask &= df["latitude"] <= max_lat
    return sum(mask)


# In[8]:


ufo_df["num_nearby"] = ufo_df.apply(
    lambda row: num_rows_in_window(
        longitude=row.longitude, latitude=row.latitude, df=ufo_df
    ),
    axis=1,
)


# Let's look at the top 10 sites:

# In[9]:


ufo_df[
    ["city", "country", "latitude", "longitude", "num_nearby"]
].drop_duplicates().sort_values(by="num_nearby", ascending=False).head(10)


# It seems Cerritos, California (or LA in general!) is the place to be!

# In[ ]:

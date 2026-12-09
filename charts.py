
# %% [markdown]
# # AI DATA VISUALIZATION ASSIGNMENT
# 
# ## TASK 8 AND TASK 9
# 
# ## Prepared using python
# 
# ## Libraries Used:
# - Matplotlib
# - Numpy
# - Pandas
# - Seaborn
# 

# %%
import seaborn as sns

print("seaborn installed successfully")

# %%
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# %% [markdown]
# ## 1. LINE CHART

# %%
months = ['January', 'February', 'March', 'April', 'May', 'June', 'July',]

sales = [20, 30, 40, 50, 60, 70, 80]

plt.figure(figsize=(10, 5))
plt.plot(months, sales, marker='o', linestyle='-', color='blue')
plt.title('Monthly Sales -line Chart')
plt.xlabel('Months')
plt.ylabel('Sales')
plt.savefig('line_chart.png', dpi=300)
plt.show()

# %% [markdown]
# ## 2. PIE CHART

# %%
import matplotlib.pyplot as plt

courses = ['ICT', 'Data Science', 'Accounting', 'Education', 'Business', ]
students = [50, 80, 30, 60, 90]

plt.figure(figsize=(10, 5))
plt.pie(students, labels=courses, autopct='%1.1f%%')
plt.title('Student per Course - Pie Chart')
plt.savefig('pie_chart.png', dpi=300)
plt.show()


# %% [markdown]
# ## 3. SCATTER PLOT

# %%
import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5,6,7,8]
marks = [10, 20, 30, 40, 50,60,70,80,]

plt.figure(figsize=(10, 5))
plt.scatter(hours, marks,color='green')
plt.title('Study Hours vs Marks - Scatter Plot')
plt.xlabel('Study Hours')
plt.ylabel('Marks')
plt.savefig('scatter_plot.png', dpi=300)
plt.show()

# %% [markdown]
# ## 4. HISTOGRAM 

# %%
import matplotlib.pyplot as plt
import matplotlib.pyplot as plt

marks = [40, 45,50,55,60,65,70,75,80,85]

plt.Figure(figsize=(10,5))
plt.hist(marks, bins=5, color='orange', edgecolor='black')

plt.title("Student Marks-Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.savefig("histogram.png",dpi=300)
plt.show()

# %% [markdown]
# ## 5. BOX PLOT

# %%
import matplotlib.pyplot as plt
marks = [10, 20, 30, 40, 50,60,70,80,85,90]

plt.figure(figsize=(10, 5))
plt.boxplot(marks)

plt.title('Student Marks - Box Plot')
plt.ylabel('Marks')
plt.savefig('box_plot.png', dpi=300)
plt.show()

# %% [markdown]
# # 6. AREA CHART

# %%
import matplotlib.pyplot as plt
days = ['Mon', 'Tues', 'Wed', 'Thurs', 'Fri']
visitors = [20, 35, 45,50,60]

plt.figure(figsize=(10, 5))
plt.fill_between(days, visitors, color='skyblue')
plt.title('Visitors- Area Chart')
plt.xlabel('Days')
plt.ylabel('Number of Visitors')
plt.savefig('area_chart.png', dpi=300)
plt.show()


# %% [markdown]
# # 7.STACKED BAR CHART

# %%
import matplotlib.pyplot as plt
classes=["A","B","C","D"]
boys=[20,30,40,50]
girls=[25,35,45,55]

plt.figure(figsize=(10, 5))
plt.bar(classes, boys, label='Boys')
plt.bar(classes, girls,bottom=boys, label='Girls')

plt.title('Students by Class-stacked Bar Chart')
plt.xlabel('Classes')
plt.ylabel('Number of Students')
plt.legend()
plt.savefig('stacked_bar.png', dpi=300)
plt.show()


# %% [markdown]
# # 8 BUBBLE CHART

# %%
import matplotlib.pyplot as plt

hours = [2,4,5,6,8]
marks = [40,55,65,75,80]
sizes = [100,200,300,400,500]

plt.figure(figsize=(10,5))
plt.scatter(hours, marks, s=sizes, alpha=0.7,color='purple')
plt.title("Hours Studied vs. Marks Obtained")
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.savefig('bubble_chart.png', dpi=300)
plt.show()

 # %%[markdown]
 # ## 9. HEATMAP

 # %%
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

data = pd.DataFrame(
    [[70,80,90],
     [60,75,85],
     [50,65,70]],
     index=["Alice", "Cate", "Ken"],
     columns=["Math", "Science", "English"]
)
plt.figure(figsize=(10, 5))
sns.heatmap(data, annot=True, cmap="coolwarm")

plt.title("Student_Marks-Heatmap")
plt.savefig("heatmap.png",dpi=300)
plt.show()


# %%[markdown]
# ## 10. RADAR

# %%
import matplotlib.pyplot as plt
import numpy as np

categories = ["Programming", "Data Science", "Web Design", "Database", "Network"]
values = [70, 85, 60, 90, 75]
angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=False).tolist()

values += values[:1]
angles += angles[:1]

plt.figure(figsize=(8, 8))
ax = plt.subplot(111, polar=True)

ax.plot(angles, values, marker ='o')
ax.fill(angles, values,  alpha=0.25)

plt.title("Student Skills-Radar Chart")
plt.savefig("radar_chart.png", dpi=300)
plt.show()

# %%[markdown]
# ## 11.DONUT CHART

# %%
import matplotlib.pyplot as plt
devices = ['Phone', 'Laptop', 'Tablet', 'Smartphone']
usage = [30, 50, 20, 40]

plt.figure(figsize=(8, 6))
plt.pie(usage, labels=devices, autopct='%1.1f%%', wedgeprops=dict(width=0.5))


plt.title('Device Usage - Donut Chart')
plt.savefig('donut_chart.png', dpi=300)
plt.show()

# %%[markdown]
# ## 12. WATERFALL CHART

# %%
import matplotlib.pyplot as plt
labels = ["start","sales","income","final", "expenses"]
values =[100,50,-30,70,-20]

bottoms = [0,100,150,110,90]
heights = [40,50,140,70,-20]

colors = ['blue', 'green', 'orange', 'purple', 'red']

plt.figure(figsize=(10, 5))
plt.bar(labels, heights, bottom=bottoms, color=colors)

plt.title('Financial Overview - Waterfall Chart')
plt.xlabel('Categories')
plt.ylabel('Amount')
plt.savefig('waterfall_chart.png', dpi=300)
plt.show()

# %%[markdown]
# ## 13.TREEMAP

# %%
import matplotlib.pyplot as plt
import squarify 
labels = ["Business", "Education", "ICT", "Data Science", "Accounting"]
sizes = [20, 30, 25, 15, 10]

colors = ['#ff9999','#66b3ff','#99ff99','#ffcc99','#c2c2f0']

plt.figure(figsize=(8, 6))
squarify.plot(sizes=sizes, label=labels, color=colors, alpha=0.8)

plt.title('Course Distribution - Treemap Chart')
plt.xlabel('Percentage')
plt.savefig('treemap_chart.png', dpi=300)
plt.show()

# %%[markdown]
# ## 14. CANDLESTICK

# %%
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
days =[1,2,3,4,5,6]

open_prices = [100, 105, 110, 108, 115, 120]
high = [110, 115, 120, 118, 125, 130]
low = [98,102,100,106,105,107]
close = [106,103,112,111,109,108]

fig,ax = plt.subplots(figsize=(10,5))

for i in range(len(days)):
    bottom = min(open_prices[i], close[i])
    height = abs(open_prices[i] - close[i])
    color = 'green' if close[i] >= open_prices[i] else 'red'
    ax.add_patch(Rectangle((days[i]-0.25, bottom), 0.5, height, color=color))

    ax.set_xlim(min(days)-1, max(days)+1)
    ax.set_ylim(min(min(open_prices), min(close))-5,
                max(max(open_prices), max(close))+5)
    plt.title('Stock Prices - Candlestick Chart')
    plt.xlabel('Days')
    plt.ylabel('Price')
    plt.savefig('candlestick_chart.png', dpi=300)
plt.show()

# %%[markdown]
# ## 15. GANNT CHART

# %%
import matplotlib.pyplot as plt

tasks = ["Planning","Design","Coding","Testing"]
start = [1,3,5,9]
duration = [2,3,4,2]

fig, ax = plt. subplots(figsize=(10,5))

for i in range(len(tasks)):
    ax.broken_barh([(start[i], duration[i])], (i-0.4,0.8))

ax.set_yticks(range(len(tasks)))
ax.set_yticklabels(tasks)
ax.invert_yaxis()
plt.title("project schedule - Gantt chart")
plt.xlabel("Days")
plt.ylabel("Tasks")
plt.savefig("gantt_chart.png",dpi=300)
plt.show()

# %%[markdown]
# ## 16. FUNNEL CHART

# %%
import matplotlib.pyplot as plt

stages = ['Visitors','Registered','Applicants','Admitted']
values =[1000,700,500,300]


fig, ax = plt.subplots(figsize=(8,5))
for i, (s, v) in enumerate(zip(stages, values)):
    ax.fill_betweenx([i-0.4, i+0.4], -v/2, v/2, color='skyblue')
    ax.text(0, i,f"{s}:{v}", ha='center', va='center')

ax.invert_yaxis()
ax.axis('off')
ax.set_title("College Admission Funnel Chart")
plt.savefig("funnel_chart.png",dpi=300)
plt.show()

# %%[markdown]
# ##  17.POLAR AREA CHART

# %% 
import matplotlib.pyplot as plt
import numpy as np

categories = ["North","South","East","West"]
values = [20,35,25,60]

angles = np. linspace(0, 2*np.pi,len(values),endpoint=False)
width = 2*np.pi/len(values)

plt.figure(figsize=(7,7))
ax = plt.subplot(111, polar=True)

ax.bar(angles, values, width=width, alpha=0.7)

ax.set_xticks(angles)
ax.set_xticklabels(categories)

plt.title("Polar Area Chart")
plt.savefig("polar_area_chart.png",dpi=300)
plt.show()

# %%[markdown]
# ## 18. VIOLIN PLOT

# %%
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

class_a = np . random . normal(60,70,100)
class_b = np . random . normal(70,12,90)

data = [class_a, class_b]

plt.Figure(figsize=(8,5))

sns.violinplot(data=data)

plt.title("StudentsMarks-Violin Plot")
plt.xlabel("Classes")
plt.ylabel("Marks")
plt.savefig("Violin Plot.png", dpi=300)
plt.show() 

# %%[markdown]
# ## 19. DENSITY PLOT

# %%
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

marks = np. random.normal(70,19,200)

plt.Figure(figsize=(10,5))
sns.kdeplot(marks,fill=True,color='purple')

plt.title("Student Marks-Density plot")
plt.xlabel("Marks")
plt.ylabel("Density")
plt.savefig("density_plot.png",dpi=300)
plt.show()

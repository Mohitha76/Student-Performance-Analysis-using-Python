import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_excel("D:\python\data\std.csv.xlsx")
df.to_csv("D:\\python\\output\\output.csv", index=False)
df=df.dropna()
df["Total_Marks"]=df['SCIENCE']+df['MATHS']+df['ENGLISH']
def grade(marks):
    if marks >= 270:
        return 'A'
    elif marks >=250:
        return 'B'
    else:
        return 'C'

df['Grade'] = df['Total_Marks'].apply(grade)
df["PASS/FAIL"]="FAIL"
result = []

for marks in df["Total_Marks"]:
    if marks >= 210:
        result.append("PASS")
    else:
        result.append("FAIL")

df["PASS/FAIL"] = result
print(df)
print("\n____ STUDENTS PERFORMANCE REPORT ____\n")
print("AVERAGE MARKS:-")
print("SCIENCE :",df['SCIENCE'].mean())
print("MATHS :",df['MATHS'].mean())
print("ENGLISH :",df['ENGLISH'].mean())
top = df.loc[df["Total_Marks"].idxmax()]
print("\nTOP PERFORMER :-\nNAME : ",top["NAME"],"\nTOTAL MARKS : ",top["Total_Marks"])
least = df.loc[df["Total_Marks"].idxmin()]
print("\nLEAST PERFORMER :-\nNAME : ",least["NAME"],"\nTOTAL MARKS : ",least["Total_Marks"])
print("\nTOTAL PASS : ",(df["PASS/FAIL"]=="PASS").sum())
print("TOTAL FAIL : ",(df["PASS/FAIL"]=="FAIL").sum())
avg = df[['MATHS','SCIENCE','ENGLISH']].mean()
plt.bar(avg.index, avg.values,color="indigo")
plt.xlabel("SUBJECTS")
plt.ylabel("AVERAGE MARKS")
plt.title("AVERAGE MARKS PER SUBJECT")
plt.savefig("D:\\python\\output\\bar_chart.png")
plt.show()
x=(df["PASS/FAIL"]=="PASS").sum()
y=(df["PASS/FAIL"]=="FAIL").sum()
plt.pie([x,y],labels=["PASS","FAIL"],colors=["maroon","yellow"],autopct='%1.1f%%')
plt.title("Pass vs Fail")
plt.savefig("D:\\python\\output\\pie_chart.png")
plt.show()
x=df["Hrs_Studied"]
y=df["Total_Marks"]
plt.plot(x,y,color="black",linestyle="--",marker="^")
plt.title("Study Hours vs Total Marks")
plt.xlabel("Hours Studied")
plt.ylabel("Total Marks")
plt.savefig("D:\\python\\output\\line_chart.png")
plt.show()
plt.hist(df["Total_Marks"], color="green")
plt.title("Marks Distribution")
plt.xlabel("Total Marks")
plt.ylabel("Students")
plt.savefig("D:\\python\\output\\hist_chart.png")
plt.show()
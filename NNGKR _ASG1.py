import pandas as pd
#Creating dataframe:
student_data={
    "Name":["krishna","Ragu","Ravi","Ashok","vikram"],
    "Hobbies":["chess","cricket","gym","chess","cricket"],
    "City":["hyderabad","vizag","kadapa","guntur","vijayawada"],
    "College":["SMCE","RVRJC","KHIT","SMCE","KHIT"],
    "Department":["CSE","EEE","IOT","EEE","CSE"],
    "Marks":[91,76,92,75,98],
    "Grades":["A+","C","A+","C","A+"]

}
df=pd.DataFrame(student_data)
print(df)
print(df.select_dtypes(int))
print(df.select_dtypes(str))
print(df.select_dtypes(object))

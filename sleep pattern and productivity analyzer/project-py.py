import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score,precision_score,recall_score
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
import warnings
warnings.filterwarnings('ignore')
dataset=pd.read_csv('student_lifestyle_dataset.csv')
print(dataset)
print(dataset.isnull().sum())
print(dataset.describe)
print(dataset.info)
print(dataset.shape)
performance_counts = dataset['Performance_Tier'].value_counts()
plt.pie(performance_counts,labels=performance_counts.index)
plt.title("Distribution of Student Performance Tiers")
plt.show()
corr1=dataset.corr(numeric_only=True)
sns.heatmap(corr1,annot=True)
plt.show()
plt.scatter(dataset['Study_Hours_Per_Day'],dataset['Current_GPA'],)
plt.title("Study Hours vs Current GPA")
plt.xlabel("Study Hours Per Day")
plt.ylabel("Current GPA")
plt.grid(True)
plt.show()
line_data = dataset.groupby('Study_Hours_Per_Day')['Current_GPA'].mean()
plt.figure(figsize=(8,5))
plt.plot(line_data.index, line_data.values, marker='o', linewidth=2)
plt.title("Average GPA by Study Hours")
plt.xlabel("Study Hours Per Day")
plt.ylabel("Average GPA")
plt.grid(True)
plt.show()
lb=LabelEncoder()
dataset['Major_Group']=lb.fit_transform(dataset['Major_Group'])
dataset['Part_Time_Job']=lb.fit_transform(dataset['Part_Time_Job'])
dataset['Performance_Tier']=lb.fit_transform(dataset['Performance_Tier'])
scal=MinMaxScaler()
dataset['Study_Hours_Per_Day']=scal.fit_transform(dataset[['Study_Hours_Per_Day']])
dataset['Screen_Time_Hours']=scal.fit_transform(dataset[['Screen_Time_Hours']])
dataset['Sleep_Hours_Per_Night']=scal.fit_transform(dataset[['Sleep_Hours_Per_Night']])
dataset['Attendance_Percentage']=scal.fit_transform(dataset[['Attendance_Percentage']])
dataset['Exercise_Days_Per_Week']=scal.fit_transform(dataset[['Exercise_Days_Per_Week']])
dataset['Stress_Level_Score']=scal.fit_transform(dataset[['Stress_Level_Score']])
print(dataset)
y=dataset['Performance_Tier']
x=dataset.drop(['Student_ID','Performance_Tier'],axis=1)
xtrain,xtest,ytrain,ytest=train_test_split(x,y,random_state=43,test_size=0.20)
#logistic regression
print()
model1=LogisticRegression()
model1.fit(xtrain,ytrain)
ypred=model1.predict(xtest)
acc1=accuracy_score(ytest,ypred)
rec=recall_score(ytest,ypred,average='weighted')
pre1=precision_score(ytest,ypred,average='weighted')
print("accuracy score for logistic regression model : ",acc1*100)
print("precision score for logistic regression model : ",pre1*100)
print("recall score for logistic regression model : ",rec*100)
#Decision tree
print()
model2=DecisionTreeClassifier()
model2.fit(xtrain,ytrain)
ypred=model2.predict(xtest)
acc2=accuracy_score(ytest,ypred)
rec=recall_score(ytest,ypred,average='weighted')
pre2=precision_score(ytest,ypred,average='weighted')
print("accuracy score for decision tree model : ",acc2*100)
print("precision score for decision tree model : ",pre2*100)
print("recall score for decision tree model : ",rec*100)
#random forest
print()
model3=RandomForestClassifier(n_estimators=5)
model3.fit(xtrain,ytrain)
ypred=model3.predict(xtest)
acc3=accuracy_score(ytest,ypred)
rec=recall_score(ytest,ypred,average='weighted')
pre3=precision_score(ytest,ypred,average='weighted')
print("accuracy score for random forest model : ",acc3*100)
print("precision score for random forest model : ",pre3*100)
print("recall score for random forest model : ",rec*100)
#knn
print()
model4=KNeighborsClassifier(n_neighbors=5)
model4.fit(xtrain,ytrain)
ypred=model4.predict(xtest)
acc4=accuracy_score(ytest,ypred)
rec=recall_score(ytest,ypred,average='weighted')
pre4=precision_score(ytest,ypred,average='weighted')
print("accuracy score for knn model : ",acc4*100)
print("precision score for knn model : ",pre4*100)
print("recall score for knn model : ",rec*100)
#naive bayes
print()
model5=GaussianNB()
model5.fit(xtrain,ytrain)
ypred=model5.predict(xtest)
acc5=accuracy_score(ytest,ypred)
rec=recall_score(ytest,ypred,average='weighted')
pre5=precision_score(ytest,ypred,average='weighted')
print("accuracy score for naive bayes model : ",acc5*100)
print("precision score for naive bayes model : ",pre5*100)
print("recall score for naive bayes model : ",rec*100)
Major_Group=int(input("major group : "))
Study_Hours_Per_Day=float(input("study hours per day : "))
Screen_Time_Hours=float(input("screen time in hours : "))
Sleep_Hours_Per_Night=float(input("sleep hours per night : "))
Exercise_Days_Per_Week=int(input("exercise days per week : "))
Attendance_Percentage=float(input("attendance percentage : "))
Part_Time_Job=int(input("does have a part time job : "))
Stress_Level_Score=int(input("stress level score : "))
Current_GPA=float(input("current GPA : "))
user_input=[[Major_Group,
            Study_Hours_Per_Day,
            Screen_Time_Hours,
            Sleep_Hours_Per_Night,
            Exercise_Days_Per_Week,
            Attendance_Percentage,
            Part_Time_Job,
            Stress_Level_Score,
            Current_GPA]]
li=[pre1,pre2,pre3,pre4,pre5]
li.sort()
if(li[len(li)-1]==pre1):
    print("logistics regression is used")
    result=model1.predict(user_input)
elif(li[len(li)-1]==pre2):
    print("decision tree is used")
    result=model2.predict(user_input)
elif(li[len(li)-1]==pre3):
    print("randomn forest is used")
    result=model3.predict(user_input)
elif(li[len(li)-1]==pre4):
    print("knn is used")
    result=model4.predict(user_input)
else:
    print("naive bayes is used")
    result=model5.predict(user_input)
if result==0:
    print("distinction")
elif result==1:
    print("First class")
else:
    print("pass")
from sklearn.naive_bayes import GaussianNB
x=[[1],[2],[3],[4],[5]]
y=[0,0,0,0,1]
model=GaussianNB()
model.fit(x,y)
predict=model.predict([[5]])
if predict[0]==1:
    print("yes")
else:
    print("fail")
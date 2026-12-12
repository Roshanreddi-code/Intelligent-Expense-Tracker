import numpy as np
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.ensemble import IsolationForest
from sklearn.metrics import mean_absolute_error, mean_squared_error, accuracy_score

EXAMPLES = {
 'Food': ['grocery supermarket','restaurant dinner','bread milk','food lunch','grocery vegetables','restaurant meal'],
 'Transport': ['bus ticket','fuel petrol','train fare','taxi ride','bus fare','fuel station'],
 'Shopping': ['clothes shirt','online shopping','shoes fashion','retail purchase','clothes jacket','online order'],
 'Entertainment': ['cinema movie','music concert','gaming subscription','theatre show','cinema ticket','music festival'],
 'Bills': ['electricity bill','water utility','internet bill','rent payment','electricity payment','water bill'],
 'Healthcare': ['doctor appointment','pharmacy medicine','hospital visit','dental treatment','doctor consultation','pharmacy prescription'],
 'Education': ['school fees','university tuition','textbook course','training class','school books','university fees'],
 'Other': ['miscellaneous item','gift donation','general expense','unknown purchase','miscellaneous charge','gift payment']}

def classifier():
    x,y = zip(*[(s,c) for c, items in EXAMPLES.items() for s in items[:4]])
    return make_pipeline(TfidfVectorizer(), LogisticRegression(random_state=42)).fit(x,y)

def classify(text):
    if not text.strip(): raise ValueError('Description required')
    model = classifier()
    if model[0].transform([text]).nnz == 0: return 'Other', 0.0
    return model.predict([text])[0], float(model.predict_proba([text]).max())

def classification_metrics():
    x,y = zip(*[(s,c) for c, items in EXAMPLES.items() for s in items[4:]])
    return accuracy_score(y, classifier().predict(x)), len(y)

def monthly_series(rows, as_of=None):
    if not rows: return pd.Series(dtype=float)
    df = pd.DataFrame(rows, columns=['amount','category','date','description'])
    df['month'] = pd.to_datetime(df.date).dt.to_period('M')
    cutoff = pd.Timestamp(as_of or pd.Timestamp.today()).to_period('M')
    df = df[df.month < cutoff]
    if df.empty: return pd.Series(dtype=float)
    return df.groupby('month').amount.sum().reindex(pd.period_range(df.month.min(), cutoff-1, freq='M'), fill_value=0)

def forecast(series):
    y = np.asarray(series, dtype=float)
    if len(y) < 6: raise ValueError('Need six completed months of records')
    actual, predicted, baseline = [], [], []
    for i in range(max(4,len(y)-3),len(y)):
        m = LinearRegression().fit(np.arange(i).reshape(-1,1),y[:i])
        actual.append(y[i]); predicted.append(max(0,float(m.predict([[i]])[0]))); baseline.append(y[i-1])
    model = LinearRegression().fit(np.arange(len(y)).reshape(-1,1),y)
    return {'prediction':max(0,float(model.predict([[len(y)]])[0])), 'mae':mean_absolute_error(actual,predicted), 'rmse':mean_squared_error(actual,predicted)**0.5, 'baseline_mae':mean_absolute_error(actual,baseline), 'test_months':len(actual)}

def anomalies(rows):
    df = pd.DataFrame(rows, columns=['amount','category','date','description'])
    if len(df)<10: return df.iloc[:0]
    features = np.log1p(df[['amount']].clip(lower=0))
    model = IsolationForest(contamination=0.1,random_state=42)
    return df.loc[model.fit_predict(features)==-1]

def budget_status(prediction, budget):
    if budget <= 0: raise ValueError('Budget must be positive')
    return 'Over budget' if prediction > budget else 'Within budget'

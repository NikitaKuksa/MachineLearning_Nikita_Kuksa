import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv('../../notebooks/daten/haeuser.csv')
X = df[['groesse_m2']]
y = df['preis_euro']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

modell = LinearRegression()
modell.fit(X_train, y_train)
y_pred = modell.predict(X_test)
print('Koeffizient:', modell.coef_[0])
print('Intercept:', modell.intercept_)
print('MSE:', mean_squared_error(y_test, y_pred))
print('R2:', r2_score(y_test, y_pred))

plt.figure(figsize=(6,4))
plt.scatter(X_test, y_test, color='steelblue', label='Echte Werte')
plt.plot(X_test, y_pred, color='crimson', label='Regression')
plt.title('Lineare Regression: Groesse -> Preis')
plt.xlabel('Groesse (m2)')
plt.ylabel('Preis (Euro)')
plt.legend()
plt.tight_layout()
plt.show()
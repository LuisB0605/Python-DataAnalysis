# Proyecto Python para la ciencia de datos
# Luis Bohorquez

# -----------------------------
# Librerías necesarias
# -----------------------------
import yfinance as yf
import pandas as pd
import requests
from bs4 import BeautifulSoup
import plotly.graph_objects as go

# -----------------------------
# Función para extraer ingresos de Macrotrends
# -----------------------------
def get_revenue(ticker):
    url = f"https://www.macrotrends.net/stocks/charts/{ticker}/{ticker.lower()}/revenue"
    html_data = requests.get(url).text
    soup = BeautifulSoup(html_data, "html.parser")
    
    tables = soup.find_all("table")
    revenue_table = None
    for table in tables:
        if "Revenue" in str(table):
            revenue_table = table
            break
    
    revenue_data = []
    if revenue_table:
        rows = revenue_table.find_all("tr")
        for row in rows[1:]:
            cols = row.find_all("td")
            if len(cols) == 2:
                date = cols[0].text.strip()
                revenue = cols[1].text.strip().replace("$","").replace(",","")
                if revenue != "":
                    revenue_data.append([date, int(revenue)])
    
    df = pd.DataFrame(revenue_data, columns=["Date", "Revenue"])
    df["Date"] = pd.to_datetime(df["Date"])
    return df

# -----------------------------
# Función para obtener datos bursátiles
# -----------------------------
def get_stock_data(ticker):
    stock = yf.Ticker(ticker)
    df = stock.history(period="max")
    df.reset_index(inplace=True)
    return df

# -----------------------------
# Función para crear gráficos
# -----------------------------
def make_graph(stock_data, revenue_data, title):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=stock_data['Date'], y=stock_data['Close'], name="Stock Close"))
    fig.add_trace(go.Bar(x=revenue_data['Date'], y=revenue_data['Revenue'], name="Revenue"))
    fig.update_layout(title=title,
                      xaxis_title="Date",
                      yaxis_title="USD",
                      template="plotly_dark",
                      barmode="overlay")
    fig.show()

# -----------------------------
# Pregunta 1 y 2: Tesla
# -----------------------------
tesla_stock = get_stock_data("TSLA")
tesla_revenue = get_revenue("TSLA")

print("\n--- Pregunta 1: 5 primeras filas de Tesla Stock ---")
print(tesla_stock.head())

print("\n--- Pregunta 2: 5 últimas filas de Tesla Revenue ---")
print(tesla_revenue.tail())

# -----------------------------
# Pregunta 3 y 4: GameStop
# -----------------------------
gme_stock = get_stock_data("GME")
gme_revenue = get_revenue("GME")

print("\n--- Pregunta 3: 5 primeras filas de GameStop Stock ---")
print(gme_stock.head())

print("\n--- Pregunta 4: 5 últimas filas de GameStop Revenue ---")
print(gme_revenue.tail())

# -----------------------------
# Pregunta 5: Gráfico de Tesla
# -----------------------------
make_graph(tesla_stock, tesla_revenue, "Tesla Stock Price and Revenue")

# -----------------------------
# Pregunta 6: Gráfico de GameStop
# -----------------------------
make_graph(gme_stock, gme_revenue, "GameStop Stock Price and Revenue")
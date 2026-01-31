function fmpIncomeStatement(ticker) {
  const apiKey = "5ltyQmPv5Bf9f7ruqKuQXvGWIoct8BPx";  // Replace with your FMP API key
  const url = `https://financialmodelingprep.com/api/v3/income-statement/${ticker}?limit=1&apikey=${apiKey}`;
  
  try {
    const response = UrlFetchApp.fetch(url);
    const data = JSON.parse(response.getContentText());
    if (data.length === 0) {
      return [`No data found for ${ticker}`];
    }
    
    // Get values only (no headers) for the most recent year
    const latestData = data[0];
    const values = Object.values(latestData);
    
    // Return values in a single row format
    return [values];
  } catch (error) {
    return [`Error fetching data for ${ticker}: ${error.message}`];
  }
}

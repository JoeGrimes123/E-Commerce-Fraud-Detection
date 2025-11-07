# Power BI Dashboard Plan: E-Commerce Fraud Detection

## 1. Main KPIs (Key Performance Indicators) - Top of the page

*   **Total Transactions:** A card showing the total number of transactions.
*   **Total Fraudulent Transactions:** A card highlighting the count of transactions where `is_fraud` is 1.
*   **Fraud Rate:** A card showing the percentage of fraudulent transactions (Total Fraud / Total Transactions).
*   **Total Amount Lost to Fraud:** A card summarizing the sum of `amount` for fraudulent transactions.

## 2. Key Visualizations

*   **Fraud over Time (Line Chart):**
    *   **X-Axis:** `transaction_time` (aggregated by day or hour).
    *   **Y-Axis:** Count of fraudulent transactions. This will help us spot trends, like fraud spiking at certain times.
*   **Fraud by Country (Map):**
    *   A world map where countries are color-coded by the number of fraudulent transactions. This will give a quick geographical overview of where fraud is concentrated.
*   **Fraud by Merchant Category (Bar Chart):**
    *   **X-Axis:** `merchant_category`.
    *   **Y-Axis:** Count of fraudulent transactions. This will show which business categories are most targeted.
*   **Fraud vs. Legitimate Transaction Amount (Box Plot or Histogram):**
    *   This will compare the distribution of transaction `amount` for both fraudulent and legitimate transactions.
*   **Suspicious Activity Indicators (Donut Charts or Bar Charts):**
    *   **Country Mismatch:** A chart showing the percentage of transactions where `country` does not equal `bin_country`.
    *   **Promo Code Usage in Fraud:** A chart comparing `promo_used` in fraudulent vs. legitimate transactions.
    *   **Shipping Distance Analysis:** A chart showing the average `shipping_distance_km` for fraudulent vs. legitimate transactions.

## 3. Interactivity & Slicers

*   **Date/Time Slicer:** Allow users to filter the entire dashboard by a specific time range.
*   **Country Slicer:** Allow filtering by `country` to drill down into specific regions.
*   **Channel Slicer:** Filter by `channel` (web/app).
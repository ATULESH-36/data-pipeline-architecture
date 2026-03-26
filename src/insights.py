import pandas as pd
class Insights:
    def __init__(self,config):
        self.config=config
    
    def generate_insights(self,df):
        print("💡Generating insights... ")
        
        ##Top cities by revenue
        Top_cities=df.groupby('customer_city')['payment_value'].sum().sort_values(ascending=False).head(10)
        print("Here are the Top 10 revenue generating cities:\n ",Top_cities)
        
        ##Top product categories
        Top_product_Categories=df.groupby('product_category_name')['payment_value'].sum().sort_values(ascending=False).head(10)
        print("Here are the Top 10 products which are ordered by custoomers very frequently:\n",Top_product_Categories)
        
        ##monthly_sales_trend
        monthly_sales=df.groupby('order_month')['payment_value'].sum()
        print("Here is our  monthly sales stats:\n ",monthly_sales)
        
        ##delivery_performance(average delivery delay)
        average_delivery_delay=df['delivery_delay'].mean()
        print(f"Average delivery delay across all orders is {average_delivery_delay:.2f} days")
        
        ##High value customers
        Priority_customers=df.groupby('customer_id')['customer_lifetime_value'].max().sort_values(ascending=False).head(10)
        print("Here are the Top 10 high value customers based on their CLV:\n",Priority_customers)
        
        return {
            "Top_cities":Top_cities,
            "Top_product_categories":Top_product_Categories,
            "monthly_sales_trend":monthly_sales,
            "delivery_performance":average_delivery_delay,
            "high_value_customers":Priority_customers
        }
    
    def save_insights(self, insights):
      print("💾 Saving insights to the output directory...")

      for key, value in insights.items():

        file_path = self.config.SUMMARY_REPORT_PATH.replace('.csv', f'_{key}.csv')

        # ✅ If value is Series/DataFrame
        if isinstance(value, (pd.Series, pd.DataFrame)):
            value.to_csv(file_path)

        # ✅ If value is scalar (float/int)
        else:
            pd.DataFrame({key: [value]}).to_csv(file_path, index=False)
      
      print("✅ Insights have been saved successfully.")      

    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    ##top cities by revenue,top product categories,monthly sales trend, delivery performance, High value customers
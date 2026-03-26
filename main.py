from config.config import config
from src.ingestion import DataIngestion
from src.validation import DataValidation
from src.transform import DataTransformation
from src.feature_engineering import FeatureEngineering
from src.insights import Insights
if __name__=='__main__':
    config=config()
    ingestion=DataIngestion(config)
    data=DataIngestion.read_all_data(ingestion)
    
    print("✔️ Data ingestion completed successfully")
    
    validation=DataValidation(config)
    validation.validate_columns(data)
    validation.check_duplicates(data)
    validation.check_nulls(data)
    validation.validate_keys(data)
    print("✔️ Data validation completed successfully.")
    
    transformation=DataTransformation(config)
    transformation.handle_missing_values(data)
    df=transformation.merge_data(data)
    print(df.shape)
    print("✔️ Data transformation completed successfully. Master dataset is ready for use.")
    
    FE=FeatureEngineering(config)
    FE.create_features(df)
    print("✔️ Feature engineering completed successfully. Final dataset is ready for use.")
    print(df.shape)
    
    insights=Insights(config)
    summary=insights.generate_insights(df)
    insights.save_insights(summary)
    
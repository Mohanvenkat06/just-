![Screenshot 2025-04-28 145859](https://github.com/user-attachments/assets/1baf97c3-110f-4d5e-9858-850e187918ac)
![Screenshot 2025-04-28 145945](https://github.com/user-attachments/assets/7f90476d-7050-4dea-8dce-bf430f59111f)
![Screenshot 2025-04-28 150007](https://github.com/user-attachments/assets/00a11054-6034-4359-8d6c-b958ffa7fd16)



📌 Project Summary
This project aims to predict the selling price of laptops based on their hardware specifications using a Machine Learning regression model. It allows users to input laptop features such as RAM, Storage, Screen Size, Resolution, Battery Life, and Weight and get an estimated price instantly through an interactive Streamlit web application.

The model was built using the XGBoost Regressor and deployed using Streamlit, providing an easy-to-use web interface.


📂 Dataset Details
Features used for prediction:

- RAM (GB)

- Storage (GB)

- Screen Size (inches)

- Screen Resolution Width

- Screen Resolution Height

- Battery Life (hours)

- Weight (kg)

Other collected features like Brand, Processor, GPU, and Operating System were not used in the final model.

🛠️ Technologies Used
:

🛠️ Technologies Used
Python

Streamlit (for web app deployment)

Boosting Algorithms (Gradient Boosting, AdaBoost, XGBoost, LightGBM)

Scikit-learn

NumPy

Pandas

Joblib (for saving the trained model)

🛠️ Project Workflow
1.Data Preprocessing: Selected the 7 most impactful numerical features for price prediction.

2.Model Training: Used an XGBoost Regressor model for high accuracy and robustness.

3.Model Saving: Saved the trained model using Joblib.

4.Web Application: Built an interactive front-end using Streamlit for real-time predictions.


📈 Model Performance
- The XGBoost model showed excellent performance during training and testing with a good R² score and low RMSE.




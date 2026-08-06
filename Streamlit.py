# ==========================================
# PHASE 1: INITIALIZATION
# ==========================================
import streamlit as st
import pandas as pd
import openpyxl as px
import os
from glob import glob

LOGO_PATH = "assets/logo.png"
os.path.exists(LOGO_PATH)
st.sidebar.image(LOGO_PATH)

# st.title("📊 Historical Executive Business Metrics Dashboard")
# st.write("Analyze preloaded historical data or upload new operational sheets.")

datasets = {}
PRELOAD_DIR = "historical_data"

all_excel_files = glob(os.path.join(PRELOAD_DIR, "*.xlsx"))

for file in all_excel_files:
     file_name = os.path.basename(file)
     datasets[file_name] = pd.read_excel(file)


# # --- USER FILE UPLOADER (OPTIONAL / ADDITIONAL) ---
# uploaded_files = st.file_uploader(
#      "Upload additional Excel report files",
#      type=["xlsx", "xls"],
#      accept_multiple_files=True
# )
#
# if uploaded_files:
#     for file in uploaded_files:
#         datasets[file.name] = pd.read_excel(file)
#
if not datasets:
     st.info("👋 No historical data found and no files uploaded. Please add Excel files to begin.")
     st.stop()
else:
     st.sidebar.caption(f"📁 Active Dataset Pool: **{len(datasets)}** file(s) available")









# 1. Configure the page (Must be the first Streamlit command in your script)
st.set_page_config(page_title="Executive KPI Dashboard", layout="wide")

# 2. Add an application header and brief description
st.title("📊 Executive Business Metrics Dashboard")
st.write("Upload operational Excel sheets to extract summary analytics and key performance indicators.")


# ==========================================
# PHASE 2: DATA INGESTION
# ==========================================
# 1. Create a file uploader that allows multiple file selections
uploaded_files = st.file_uploader(
     "Upload one or more Excel report files",
     type=["xlsx", "xls"],
     accept_multiple_files=True
)

# Initialize a dictionary to store parsed data: {"filename.xlsx": dataframe}
# datasets = {}

if uploaded_files or all_excel_files:
     # 2. Loop through each uploaded file and convert it into a Pandas DataFrame
     for file in uploaded_files:
          name = file.name
          datasets[name] = pd.read_excel(file)


     st.success(f"Successfully ingested {len(datasets)} file(s).")

else:
     st.info("👋 Please drag and drop your Excel reports above to begin analysis.")
     st.stop()  # Halts execution here until at least one file is uploaded

# ==========================================
# PHASE 3: USER CONTROLS (SIDEBAR)
# ==========================================
st.sidebar.header("Control Panel")

# 1. Get a list of uploaded file names from our dictionary keys


file_options = list(datasets.keys())

# 2. Create a dropdown select box in the sidebar
selected_filename = st.sidebar.selectbox("Select Active Dataset", options=file_options)

# 3. Retrieve the active DataFrame based on user selection
active_df = datasets[selected_filename]

# DEBUG TEST: Verify active_df is updating by showing a quick row count
st.sidebar.write(f"Loaded rows: {len(active_df)}")











# ==========================================
# PHASE 4: SALES METRIC CALCULATIONS
# ==========================================

# Dictionary to hold computed sales metrics so the user can toggle them on/off later




def sales(active_df):
     sales_metrics = {}
     week_total = 0
     month_total = 0
     # --- 1. OVERALL REVENUE ---
     if "Total" in active_df.columns:
          sales_metrics["Total Revenue"] = active_df["Total"].sum()



     # --- 2. TIME-BASED REVENUE (MONTH & WEEK) ---
     # TODO: Use the values in column date to group active_df by month and week. Use this to calculate 2 key KPIs (“Revenue per Month” and “Revenue per Week”)
     for blumpkin in active_df.columns:
          week_total = active_df[["Week", "Total"]].groupby("Week").sum()
          month_total = active_df[["month_num", "Total"]].groupby("month_num").sum()


     sales_metrics["Week total"] = week_total
     sales_metrics["Month total"] = month_total


     rounds_total = 0
     chairs_total = 0
     longs_total = 0
     # --- 3. DIRECT PRODUCT SALES (COLUMN SUMS) ---
     # TODO: Calculate the sum for the current product column to see how many sales of each product we had over the year.
     direct_product_cols = ["Rounds", "Longs", "Chairs"]
     for rounds in active_df.columns:
          rounds_total = active_df["Rounds"].sum()
          longs_total = active_df["Longs"].sum()
          chairs_total = active_df["Chairs"].sum()



     sales_metrics["Rounds"] = rounds_total
     sales_metrics["Longs"] = longs_total
     sales_metrics["Chairs"] = chairs_total




     # --- 4. PATTERN-MATCHED PRODUCT SALES ("Main" COLUMN) ---
     # TODO: count the occurrences of each of the pattern products in the
     # “Main” column of the file.
     pattern_products = ["20x20", "20x40", "20x60", "20x80", "dance floor"]
     # Convert text to lowercase first to ensure search isn't case-sensitive
     main_series_lower = active_df["Main"].astype(str).str.lower()
     amount_of_occurences = len(main_series_lower)


     sales_metrics["Amount of Occurrences"] = amount_of_occurences


     st.sidebar.header("🎯 Dashboard Customization")
     all_sales_keys = list(sales_metrics.keys())
     selected_sales = st.sidebar.multiselect("Select Sales KPIs", options = all_sales_keys, default=all_sales_keys)

     st.subheader("💰 Sales Metrics")

     for sales in selected_sales:
          if sales == "Total Revenue":
               st.write(f"Total Revenue - ${(sales_metrics["Total Revenue"])}")
          elif sales == "Rounds":
               st.write(f"We sold - {(sales_metrics["Rounds"])} round tables")
          elif sales == "Longs":
               st.write(f"We sold - {(sales_metrics["Longs"])} long tables")
          elif sales == "Chairs":
               st.write(f"We sold - {(sales_metrics["Chairs"])} chairs")
          elif sales == "Amount of Occurrences":
               st.write(f"We sold {(amount_of_occurences)} pattern products")
          else:
               st.write(sales_metrics[sales])




          # if not selected_sales:
          #      st.info("No Sales API Selected")
          # else:
          #      for all_sales_keys in selected_sales:
          #           sales_metrics = selected_sales[all_sales_keys]
          #           if isinstance(sales_metrics, (int, float)):
          #                st.metric(all_sales_keys, sales_metrics)
          #           else:
          #                if isinstance(sales_metrics, (pd. Series, pd.DataFrame)):
          #                     st.dataframe(all_sales_keys, use_container_width=True)




     st.markdown("---")



# ==========================================
# PHASE 5: INQUIRY METRIC CALCULATIONS
# ==========================================
def inquiry(active_df):
     inquiry_metrics = {}

     if "Submitted On" in active_df.columns:
          # Convert 'Submitted On' column to pandas Datetime format
          submitted_dt = pd.to_datetime(active_df["Submitted On"], errors='coerce')

          # 1. Total Inquiries (Total non-null rows)
          inquiry_metrics["Total Inquiries"] = submitted_dt.dropna().count()

          # 2. Inquiries per Month
          # HINT: You can extract the month using submitted_dt.dt.to_period('M')
          # Then use .value_counts() to count inquiries per month.
          # TODO: Compute value_counts for Month and assign to inquiry_metrics["Inquiries per Month"]
          inquiry_metrics["Inquiries per Month"] = (
               submitted_dt.dt.to_period("M").value_counts()
          )

          # 3. Inquiries per Week
          # TODO: Compute value_counts for Week and assign to inquiry_metrics["Inquiries per Week"]
          inquiry_metrics["Inquiries per Week"] = submitted_dt.dt.isocalendar().week.value_counts()
          # st.write("This is the Inquiries per Month")
          # st.write(inquiry_metrics["Inquiries per Month"])
          # st.write("This is the Inquiries per Week")
          # st.write(inquiry_metrics["Inquiries per Week"])

          inquiry_metrics["Events per Week"] = active_df['Event Date']
          event_per_week = inquiry_metrics['Events per Week']
          inquiry_metrics["Events per Week"] = event_per_week.dt.isocalendar().week.value_counts()
          # st.write("This is the Events per Week")
          # st.write(inquiry_metrics["Events per Week"])

   #Tables for event date rather than Submitted on
     # ==========================================
     # PHASE 6: DYNAMIC KPI DASHBOARD BUILDER
     # ==========================================

     st.sidebar.header("🎯 Dashboard Customization")

     # --- 1. USER KPI SELECTION ---
     # Combine all computed metric keys into options

     all_inquiry_keys = list(inquiry_metrics.keys())

     # TODO: Create a sidebar multiselect widget for Sales KPIs



     # TODO: Create a sidebar multiselect widget for Inquiry KPIs

     selected_inquiries = st.sidebar.multiselect("Select Inquiries KPI", options = all_inquiry_keys, default=all_inquiry_keys)


     # --- 2. RENDER SELECTED SALES KPIs ---

     # TODO: Write a loop or column display logic to show ONLY the user-selected Sales KPIs
     # HINT: If the value in sales_metrics is a single number, use st.metric()
     # HINT: If the value is a grouped Series (like Revenue per Month), display it as a table using st.dataframe()



     # --- 3. RENDER SELECTED INQUIRY KPIs ---
     st.subheader("📩 Inquiry Metrics")

     # TODO: Write rendering logic to display the selected Inquiry KPIs
     # HINT: Use st.metric() for total counts and st.dataframe() for group counts (Monthly/Weekly)
     if not selected_inquiries:
          st.info("No Inquiries API Selected")
     else:
          for metrics in inquiry_metrics:
               if metrics == "Total Inquiries":
                    st.write(f"There was a Total of {(inquiry_metrics[metrics])} Inquiries")
               else:
                    st.write(inquiry_metrics[metrics])




          # for selected_inquiries in selected_inquiries:
          #      kpi_data = inquiry_metrics[selected_inquiries]
          #      st.write(kpi_data)
          #      if isinstance(kpi_data, (int, float)):
          #           st.metric(selected_inquiries, kpi_data)
          #           st.write(inquiry_metrics[selected_inquiries])
          #      elif isinstance(inquiry_metrics, (pd.Series, pd.DataFrame)):
          #           st.dataframe(selected_inquiries, use_container_width=True)


if "Submitted On" in active_df.columns:
     active_df['Submitted On'] = pd.to_datetime(active_df['Submitted On'])
     active_df['month_num'] = active_df['Submitted On'].dt.month
     inquiry(active_df)
else:
     active_df['Date'] = pd.to_datetime(active_df['Date'])
     active_df['month_num'] = active_df['Date'].dt.month
     sales(active_df)
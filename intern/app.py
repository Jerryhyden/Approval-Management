import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
import seaborn as sns

# Load the data
data_file = "Approval_Management_Dataset.csv"
df = pd.read_csv(data_file)

# Clean column names
df.columns = df.columns.str.strip()

# Convert date columns safely
df["SubmissionDate"] = pd.to_datetime(df["SubmissionDate"], errors='coerce')
df["ApprovalDate"] = pd.to_datetime(df["ApprovalDate"], errors='coerce')

# Page title
st.title("Approval Management Dashboard")
st.write("Explore and visualize approval data across departments and priorities.")

# Sidebar filter: Submission Date
st.sidebar.header("📅 Filter by Submission Date")
start_date = st.sidebar.date_input("Start Date", df["SubmissionDate"].min().date())
end_date = st.sidebar.date_input("End Date", df["SubmissionDate"].max().date())
mask = (df["SubmissionDate"] >= pd.to_datetime(start_date)) & (df["SubmissionDate"] <= pd.to_datetime(end_date))
df = df.loc[mask]

# Requests by Department
requests_by_department = df.groupby("Department")["RequestID"].count()
st.subheader("📊 Requests by Department")
st.bar_chart(requests_by_department)

# Requests by Priority
requests_by_priority = df.groupby("Priority")["RequestID"].count()
st.subheader("🎯 Requests by Priority")
st.write(requests_by_priority)

colors = sns.color_palette("Set2", n_colors=len(requests_by_priority))
fig1, ax1 = plt.subplots(figsize=(5, 5))
requests_by_priority.plot(kind="pie", autopct="%1.1f%%", startangle=90, ylabel="", colors=colors, ax=ax1)
ax1.set_title("Priority Distribution")
st.pyplot(fig1)

# Approval Status Counts
approval_status_counts = df.groupby("ApprovalStatus")["RequestID"].count()
st.subheader("✅ Approval Status Counts")
st.bar_chart(approval_status_counts)

# Time to Approval (for Approved only)
approved_df = df[(df["ApprovalStatus"] == "Approved") & (df["ApprovalDate"].notnull())].copy()
approved_df["TimeToApproval"] = (approved_df["ApprovalDate"] - approved_df["SubmissionDate"]).dt.days
average_approval_time = approved_df["TimeToApproval"].mean()
st.subheader("⏱ Average Time to Approval")
st.write(f"Average time to approval: **{average_approval_time:.2f} days**")

# Histogram: Time to Approval
if not approved_df.empty:
    st.subheader("📈 Distribution of Time to Approval")
    fig2, ax2 = plt.subplots()
    approved_df["TimeToApproval"].plot(kind="hist", bins=10, color="skyblue", edgecolor="black", ax=ax2)
    ax2.set_xlabel("Days to Approval")
    ax2.set_ylabel("Frequency")
    ax2.set_title("Histogram of Time to Approval")
    st.pyplot(fig2)

# Export processed data
df.to_csv("processed_large_approval_management.csv", index=False)

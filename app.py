import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from analysis import analyze_data

# PDF imports
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO

st.set_page_config(page_title="Shadow Revenue AI", layout="wide")

st.title("Shadow Revenue AI – Profit Optimization System")

# PDF function
def generate_pdf(total_revenue, total_cost, total_profit, loss, gain):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()
    content = []

    content.append(Paragraph("Shadow Revenue AI Report", styles['Title']))
    content.append(Spacer(1, 20))

    content.append(Paragraph(f"Total Revenue: ₹{total_revenue}", styles['Normal']))
    content.append(Paragraph(f"Total Cost: ₹{total_cost}", styles['Normal']))
    content.append(Paragraph(f"Total Profit: ₹{total_profit}", styles['Normal']))
    content.append(Spacer(1, 10))

    content.append(Paragraph(f"Estimated Loss: ₹{loss}", styles['Normal']))
    content.append(Paragraph(f"Potential Profit Gain: ₹{gain}", styles['Normal']))

    doc.build(content)
    buffer.seek(0)
    return buffer


uploaded_file = st.file_uploader("Upload your business data (CSV)", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("Data Preview")
    st.dataframe(df)

    # Charts
    if 'revenue' in df.columns:
        st.subheader("Revenue Trend")
        plt.figure()
        plt.plot(df['revenue'])
        st.pyplot(plt)

    if 'cost' in df.columns:
        st.subheader("Cost Trend")
        plt.figure()
        plt.plot(df['cost'])
        st.pyplot(plt)

    # Financial Dashboard
    if 'revenue' in df.columns and 'cost' in df.columns:
        total_revenue = df['revenue'].sum()
        total_cost = df['cost'].sum()
        total_profit = total_revenue - total_cost

        st.subheader("Financial Performance Dashboard")

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Revenue", f"₹{total_revenue}")
        col2.metric("Total Cost", f"₹{total_cost}")
        col3.metric("Total Profit", f"₹{total_profit}")

        # Hidden Loss
        st.subheader("Hidden Loss Detection")
        cost_ratio = total_cost / total_revenue

        if cost_ratio > 0.7:
            loss = int(total_cost * 0.15)
            st.error(f"Estimated Hidden Loss: ₹{loss}")
        else:
            loss = 0
            st.success("No major hidden losses detected")

        # Profit Opportunity
        st.subheader("Profit Opportunity")
        gain = int(total_revenue * 0.1)
        st.success(f"Potential Profit Increase: ₹{gain}")

        # PDF Download
        st.subheader("Download Business Report")
        pdf = generate_pdf(total_revenue, total_cost, total_profit, loss, gain)

        st.download_button(
            label="Download PDF Report",
            data=pdf,
            file_name="business_report.pdf",
            mime="application/pdf"
        )

    # AI Insights
    st.subheader("AI Insights")
    results = analyze_data(df)

    for r in results:
        st.success(r)
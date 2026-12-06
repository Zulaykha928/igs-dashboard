import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="IGS Dashboard",
    layout="wide"
)

st.title("Inclusive Growth Score Dashboard")
st.write("Explore census tract data and growth scores.")

if "token" not in st.session_state:
    st.session_state.token = None

if st.session_state.token is None:
    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        response = requests.post(
            f"{API_URL}/token",
            data={
                "grant_type": "password",
                "username": username,
                "password": password
            }
        )

        if response.status_code == 200:
            st.session_state.token = response.json()["access_token"]
            st.rerun()
        else:
            st.error("Login failed.")

else:
    st.sidebar.success("Logged in")

    if st.sidebar.button("Logout"):
        st.session_state.token = None
        st.rerun()

    headers = {
        "Authorization": f"Bearer {st.session_state.token}"
    }

    response = requests.get(
        f"{API_URL}/tracts/",
        headers=headers
    )

    if response.status_code == 200:
        df = pd.DataFrame(response.json())
        st.sidebar.header("Filters")

        tract_list = sorted(df["census_tract"].unique())

        selected_tracts = st.sidebar.multiselect(
            "Filter census tracts",
            tract_list,
            default=tract_list
        )

        min_score = st.sidebar.slider(
            "Minimum Inclusion Score", 0, 100, 0
        )

        filtered_df = df[
            (df["census_tract"].isin(selected_tracts)) &
            (df["inclusion_score"] >= min_score)
        ]

        st.subheader("Inclusion vs. Growth")

        scatter = px.scatter(
            filtered_df,
            x="inclusion_score",
            y="growth_score",
            color="census_tract"
        )

        st.plotly_chart(scatter, use_container_width=True)
        st.subheader("Census Tract Data")
        st.dataframe(filtered_df)

        st.metric("Total Census Tracts", len(df))

        score = st.selectbox(
            "Select a score to visualize",
            [
                "inclusion_score",
                "growth_score",
                "economy_score",
                "community_score"
            ]
        )

        fig = px.bar(
            df,
            x="census_tract",
            y=score,
            color=score,
            title="Census Tract Score Comparison"
        )
        fig.update_xaxes(type="category")
        st.plotly_chart(fig, use_container_width=True)
        st.subheader("Average Inclusion Score Comparison")

        low_scores = [
            row["inclusion_score"]
            for _, row in df.iterrows()
            if row["inclusion_score"] < 60
        ]

        high_scores = [
            row["inclusion_score"]
            for _, row in df.iterrows()
            if row["inclusion_score"] >= 60
        ]

        comparison = pd.DataFrame({
            "Group": ["Lower Inclusion", "Higher Inclusion"],
            "Average Score": [
                sum(low_scores) / len(low_scores) if low_scores else 0,
                sum(high_scores) / len(high_scores) if high_scores else 0
            ]
        })

        chart = px.bar(
            comparison,
            x="Group",
            y="Average Score",
            color="Group"
        )

        st.plotly_chart(chart, use_container_width=True)

        st.caption("Groups are based on inclusion scores, not verified income levels.")

        st.info("Ethics Notice: Data is aggregated at the census tract level to help protect privacy.")
        st.subheader("Individual Census Tract")

        selected = st.selectbox(
            "Select a census tract",
            df["census_tract"]
        )

        result = requests.get(
            f"{API_URL}/tracts/{selected}",
            headers=headers
        )

        if result.status_code == 200:
            st.json(result.json())

    else:
        st.error("Unable to retrieve census tract data.")
import streamlit as st
import pandas as pd
from pathlib import Path
from jinja2 import Environment, FileSystemLoader
import logging

env = Environment(loader=FileSystemLoader("templates"))
template = env.get_template("report.html")

st.set_page_config(
    page_title="DataLens",
    page_icon="📊",
    layout="wide"
)
streamlit_css_path = Path(__file__).resolve().parent/'streamlit.css'
streamlit_css=streamlit_css_path.read_text(encoding='utf-8')
st.markdown(f'<style>{streamlit_css}</style>',unsafe_allow_html=True)

can_process = False
should_process = False

path = Path("logs")
path.mkdir(exist_ok=True)
path_log = path / "datalens.log"
print(path_log.resolve())
logging.basicConfig(
    filename=path_log,
    level=logging.INFO,
    format="%(asctime)s,%(levelname)s,%(message)s",
    encoding="utf-8",
)


uploaded_file = st.file_uploader("upload your file", type=["csv", "xlsx"])


@st.cache_resource
def setup():
    logging.info("application started")
    return True


setup()

if uploaded_file:
    name_file = uploaded_file.name
    if name_file.endswith(".csv"):
        read_file = pd.read_csv
    elif name_file.endswith(".xlsx"):
        read_file = pd.read_excel
    if uploaded_file.size == 0:
        st.error("The uploaded file is empty. Please upload a valid file.")
    else:
        try:
            preview = read_file(uploaded_file, header=None, nrows=5)
            if preview.empty:
                st.info("This file contains no data.")
            else:
                logging.info("file preview loaded successfully")
                st.dataframe(preview.astype("string"))
                uploaded_file.seek(0)
                header_option = st.selectbox(
                    "Header Settings",
                    ["choose header setting", "first row", "select row", "no header"],
                )
                can_process = True
        except pd.errors.EmptyDataError:
            st.error("The uploaded file contains no data.")
            logging.warning("uploaded file contains no data")
        except pd.errors.ParserError:
            st.error('The CSV file has an invalid format.')
            logging.exception("invalid CSV format")
        except Exception:
            st.error("Unable to read the uploaded file.")
            logging.exception("failed to read uploaded file preview")
        if can_process:
            if header_option != "choose header setting":
                if header_option == "first row":
                    should_process = True
                    header = 0
                elif header_option == "select row":
                    selected_row = st.number_input(
                        label="Select the row containing column names",
                        min_value=2,
                        max_value=5,
                    )
                    apply_header = st.button(label="Apply header")
                    if apply_header:
                        should_process = True
                        header = selected_row - 1
                elif header_option == "no header":
                    should_process = True
                    header = None
            if should_process:
                try:
                    df = read_file(uploaded_file, header=header)
                    logging.info("file processed successfully")
                except Exception:
                    logging.exception("failed to process uploaded file")
                    st.error("unable to process the uploaded file.")
                else:
                    rows_before = df.shape[0]
                    columns_before = df.shape[1]
                    df = df.dropna(how="all")
                    df = df.dropna(axis=1, how="all")
                    rows_removed = rows_before - df.shape[0]
                    columns_removed = columns_before - df.shape[1]
                    total_rows = df.shape[0]
                    total_columns = df.shape[1]
                    st.dataframe(df.astype("string"))
                    numeric_columns = df.select_dtypes(include="number")
                    numeric_columns = numeric_columns.shape[1]
                    text_columns = df.select_dtypes(include=["object", "string"])
                    text_columns = text_columns.shape[1]
                    missing_count = df.isnull().sum()
                    file_size_kb = round(uploaded_file.size / 1024, 2)
                    
                    st.subheader('General Overview')
                    col1,col2=st.columns(2)
                    col1.metric('Total Rows',total_rows)
                    col2.metric('Total Columns',total_columns)
                    col2.metric('File Size',file_size_kb)
                    col1.metric('Missing Values',missing_count.sum())

                
                    data_type = df.dtypes.reset_index()
                    data_type.columns = ["columns name", "data type"]
                    data_type["data type"] = data_type["data type"].astype(str)
                
                    missing_percentage = round(df.isnull().mean() * 100, 2)
                    missing_summary = pd.DataFrame(
                        {
                            "missing count": missing_count,
                            "missing %": missing_percentage,
                        }
                    )
                    missing_summary = missing_summary[
                        missing_summary["missing count"] > 0
                    ]
                    if missing_summary.empty:
                        st.write("no missing values found!")
                        result_html = "<p>No missing values found!</p>"
                    else:

                        missing_details = df.isnull().stack()
                        missing_details = missing_details[missing_details]
                        missing_details = missing_details.index
                        missing_details = missing_details.to_frame(index=False)
                        missing_details.columns = ["Row", "Column"]
                        missing_rows = missing_details.groupby("Column")["Row"].agg(
                            list
                        )
                        result = missing_summary.join(missing_rows)
                        result=result.reset_index()
                        result=result.rename(columns={'index':'Column'})
                        result_html = result.to_html(index=False)
                    data_type_html = data_type.to_html(index=False)
                    css_path = Path(__file__).resolve().parent / "style.css"
                    css_content = css_path.read_text(encoding="utf-8")
                    html_output = template.render(
                        rows=total_rows,
                        columns=total_columns,
                        rows_removed=rows_removed,
                        columns_removed=columns_removed,
                        numeric_columns=numeric_columns,
                        text_columns=text_columns,
                        file_size=file_size_kb,
                        data_type_html=data_type_html,
                        css_content=css_content,
                        result_missing=result_html,
                    )
                    st.download_button(
                        label="Download HTML Report",
                        data=html_output,
                        file_name="Datalens_Report.html",
                        mime="text/html",
                    )
                    st.html(html_output)

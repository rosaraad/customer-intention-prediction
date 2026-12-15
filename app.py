import joblib
import pandas as pd
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="پیش‌بینی خرید مشتریان",
    layout="wide"
)


CSS_PATH = Path("static/style.css")

with open(CSS_PATH, encoding="utf-8") as file:
    css = file.read()

st.markdown(
    f"<style>{css}</style>",
    unsafe_allow_html=True
)

MODEL_PATH = Path("models/best_model.joblib")


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


st.title("پیش‌ بینی احتمال خرید مشتریان")

st.caption(
    "با وارد کردن اطلاعات یک جلسه بازدید از فروشگاه اینترنتی، "
    "احتمال خرید مشتری را پیش‌بینی کنید."
)

if not MODEL_PATH.exists():
    st.error(
        "فایل مدل آموزش‌دیده پیدا نشد. "
        "ابتدا مدل را در نوت‌بوک آموزش دهید و در مسیر models ذخیره کنید."
    )
    st.stop()

try:
    model = load_model()
except Exception as e:
    st.error(f"خطا در بارگذاری مدل: {e}")
    st.stop()

with st.form("prediction_form"):

    col1, col2, col3 = st.columns(
        [1, 1, 1],
        gap="large"
    )

    with col1:
        st.markdown("### فعالیت مشتری")

        administrative = st.number_input(
            "تعداد صفحات مدیریتی بازدیدشده",
            min_value=0,
            value=0,
            step=1,
            help="تعداد صفحات مربوط به بخش‌های مدیریتی فروشگاه که مشتری مشاهده کرده است."
        )

        administrative_duration = st.number_input(
            "مدت حضور در صفحات مدیریتی (ثانیه)",
            min_value=0.0,
            value=0.0
        )

        informational = st.number_input(
            "تعداد صفحات اطلاعاتی بازدیدشده",
            min_value=0,
            value=0,
            step=1
        )

        informational_duration = st.number_input(
            "مدت حضور در صفحات اطلاعاتی (ثانیه)",
            min_value=0.0,
            value=0.0
        )

        product_related = st.number_input(
            "تعداد صفحات مرتبط با محصولات",
            min_value=0,
            value=1,
            step=1
        )

        product_related_duration = st.number_input(
            "مدت حضور در صفحات محصولات (ثانیه)",
            min_value=0.0,
            value=0.0
        )

    with col2:
        st.markdown("### رفتار مشتری در سایت")

        bounce_rates = st.number_input(
            "نرخ خروج سریع",
            min_value=0.0,
            max_value=1.0,
            value=0.02,
            step=0.01,
            format="%.4f",
            help="نسبت بازدیدهایی که بدون تعامل بیشتر با سایت پایان یافته‌اند."
        )

        exit_rates = st.number_input(
            "نرخ خروج از صفحات",
            min_value=0.0,
            max_value=1.0,
            value=0.05,
            step=0.01,
            format="%.4f"
        )

        page_values = st.number_input(
            "ارزش صفحات بازدیدشده",
            min_value=0.0,
            value=0.0
        )

        special_day = st.number_input(
            "نزدیکی به مناسبت‌های ویژه",
            min_value=0.0,
            max_value=1.0,
            value=0.0,
            step=0.1
        )

        month = st.selectbox(
            "ماه بازدید",
            [
                "Feb", "Mar", "May", "June", "Jul",
                "Aug", "Sep", "Oct", "Nov", "Dec"
            ],
            format_func=lambda x: {
                "Feb": "فوریه",
                "Mar": "مارس",
                "May": "مه",
                "June": "ژوئن",
                "Jul": "ژوئیه",
                "Aug": "اوت",
                "Sep": "سپتامبر",
                "Oct": "اکتبر",
                "Nov": "نوامبر",
                "Dec": "دسامبر"
            }[x]
        )

        weekend = st.selectbox(
            "آیا بازدید در روز آخر هفته بوده است؟",
            [False, True],
            format_func=lambda x: "بله" if x else "خیر"
        )

    with col3:
        st.markdown("### اطلاعات فنی بازدید")

        operating_systems = st.number_input(
            "شناسه سیستم‌عامل",
            min_value=1,
            max_value=8,
            value=2,
            step=1
        )

        browser = st.number_input(
            "شناسه مرورگر",
            min_value=1,
            max_value=13,
            value=2,
            step=1
        )

        region = st.number_input(
            "شناسه منطقه جغرافیایی",
            min_value=1,
            max_value=9,
            value=1,
            step=1
        )

        traffic_type = st.number_input(
            "نوع کانال ورود به وب‌سایت",
            min_value=1,
            max_value=20,
            value=2,
            step=1
        )

        visitor_type = st.selectbox(
            "نوع مشتری",
            [
                "Returning_Visitor",
                "New_Visitor",
                "Other"
            ],
            format_func=lambda x: {
                "Returning_Visitor": "مشتری بازگشتی",
                "New_Visitor": "بازدیدکننده جدید",
                "Other": "سایر"
            }[x]
        )


    submitted = st.form_submit_button(
        "🔍 پیش‌بینی احتمال خرید",
        use_container_width=True
    )

if submitted:

    input_data = pd.DataFrame([{
        "Administrative": administrative,
        "Administrative_Duration": administrative_duration,
        "Informational": informational,
        "Informational_Duration": informational_duration,
        "ProductRelated": product_related,
        "ProductRelated_Duration": product_related_duration,
        "BounceRates": bounce_rates,
        "ExitRates": exit_rates,
        "PageValues": page_values,
        "SpecialDay": special_day,
        "Month": month,
        "OperatingSystems": operating_systems,
        "Browser": browser,
        "Region": region,
        "TrafficType": traffic_type,
        "VisitorType": visitor_type,
        "Weekend": weekend
    }])

    try:
        prediction = model.predict(input_data)[0]
        probability = model.predict_proba(input_data)[0][1]

        st.divider()
        st.subheader("📊 نتیجه پیش‌بینی")

        result_col, probability_col = st.columns(2)

        with result_col:
            if prediction == 1:
                st.success("احتمال خرید مشتری وجود دارد!")
            else:
                st.warning("احتمال خرید مشتری پایین پیش‌بینی شده است.")

        with probability_col:
            st.metric(
                "احتمال پیش‌بینی‌شده خرید",
                f"{probability:.2%}"
            )

        st.progress(float(probability))

        st.caption(
            "این نتیجه بر اساس مدل یادگیری ماشین محاسبه شده "
            "و تضمینی برای رفتار واقعی مشتری نیست."
        )

    except Exception as e:
        st.error(f"در انجام پیش‌بینی خطایی رخ داد: {e}")

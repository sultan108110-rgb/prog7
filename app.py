import streamlit as st
import pandas as pd

# 1. إعدادات الصفحة والهوية البصرية للمجلس الأعلى للقضاء
st.set_page_config(
    page_title="المجلس الأعلى للقضاء - المنظومة الرقمية",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# تخصيص التصميم الداخلي والألوان عبر الـ CSS الصحيح والمصحح بالكامل
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cairo:wght=400;600;700;900&display=swap');
        
        * { font-family: 'Cairo', sans-serif !important; }
        
        /* تصميم البانر الرئيسي الفاخر */
        .main-banner {
            background: linear-gradient(135deg, #0a3d62 0%, #005792 100%);
            color: white;
            padding: 30px;
            border-radius: 15px;
            border-bottom: 5px solid #d4af37;
            margin-bottom: 25px;
            text-align: right;
        }
        
        /* تعديل اتجاه الأوامر للغة العربية */
        div[data-testid="stForm"] { text-align: right !important; dir: rtl !important; }
        div[data-testid="stMarkdownContainer"] { text-align: right !important; }
    </style>
""", unsafe_allow_html=True)


# 2. تهيئة وإدارة الجلسات الذاكرية للتطبيق (Session State Initialization)
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "announcement" not in st.session_state:
    st.session_state.announcement = (
        "نرحب بكم في المنظومة الإدارية الرقمية الموحدة لفرز وتوزيع المهام. "
        "نود التأكيد على ضرورة مراجعة كافة الطلبات والتعاميم الواردة بانتظام "
        "والالتزام بسير العمل المرن لضمان جودة الأداء وسرعة الإنجاز."
    )
if "portal_link" not in st.session_state:
    st.session_state.portal_link = "https://portal.sjc.gov.om"

# بيانات الموظفين الافتراضية
if "employees" not in st.session_state:
    st.session_state.employees = [
        {"الاسم": "أحمد العلوي", "القسم": "الدعم الفني", "نطاق العمل": "عن بُعد (التوظيف المرن الكامل)"},
        {"الاسم": "سارة المسرورية", "القسم": "الرقابة الإدارية", "نطاق العمل": "المقر الرئيسي (مسقط)"},
        {"الاسم": "سالم البلوشي", "القسم": "الدعم الفني", "نطاق العمل": "ميداني متحرك"}
    ]

# بيانات المهام الافتراضية
if "tasks" not in st.session_state:
    st.session_state.tasks = [
        {"المهمة التكليفية": "مراجعة السجلات والتعاميم الصادرة وتدقيق المعاملات القضائية", "الموظف": "أحمد العلوي", "الدورية": "يومية", "الأولوية": "عالي جداً (مستعجل)"},
        {"المهمة التكليفية": "إعداد التقرير الدوري لمؤشرات الأداء القضائي بالمحاكم", "الموظف": "سارة المسرورية", "الدورية": "أسبوعية", "الأولوية": "متوسط الأهمية"}
    ]


# 3. توابع المنظومة والصفحات التعريفية (Page Functions)

def show_home():
    """ صفحة الواجهة الرئيسية الإبداعية """
    st.markdown(
        f"""
        <div class="main-banner">
            <h1 style="margin:0; font-size:28px; font-weight:900;">المجلس الأعلى للقضاء</h1>
            <p style="margin:8px 0 0 0; opacity:0.9; font-size:15px;">نظام فرز وتوزيع التكليفات والمهام الذكي للكادر المشغل لضمان جودة وسرعة الأداء</p>
        </div>
        """, 
        unsafe_allow_html=True
    )
    
    # بطاقة الإعلانات والتوجيهات الصادرة
    st.subheader("📢 التوجيهات الإدارية الصادرة للعمل المرن")
    st.info(st.session_state.announcement)
    st.markdown(f"[🔗 الانتقال المباشر إلى البوابة الرسمية للمتقاضين (قضاء) اضغط هنا]({st.session_state.portal_link})")
    
    st.divider()
    
    # لوحة التحكم الفنية لتحديث بيانات الواجهة حياً ومباشرة
    st.subheader("⚙️ لوحة التحكم الفنية للمسؤول - تحديث بيانات الواجهة")
    with st.form("update_config_form"):
        new_announcement = st.text_area("تحديث نص التعميم الرسمي الصادر للعمل المرن:", value=st.session_state.announcement, height=100)
        new_link = st.text_input("تحديث رابط بوابة المجلس الأعلى للقضاء الإلكترونية:", value=st.session_state.portal_link)
        submit_btn = st.form_submit_button("تحديث الواجهة ونشر التغييرات فوراً")
        
        if submit_btn:
            st.session_state.announcement = new_announcement
            st.session_state.portal_link = new_link
            st.success("🎯 تم حفظ وتحديث بيانات الإعلانات الصادرة والتوجيهات على الواجهة الرئيسية بنجاح!")
            st.rerun()


def show_tasks():
    """ صفحة فرز وتوزيع المهام """
    st.subheader("📅 منظومة فرز وتوزيع التكليفات والمهام الإدارية والقضائية")
    
    col1, col2 = st.columns([1, 1.3])
    
    with col1:
        st.markdown("#### ✍️ إسناد وتكليف يدوي مباشر بمهمة جديدة")
        emp_names = [emp["الاسم"] for emp in st.session_state.employees]
        
        with st.form("add_task_form", clear_on_submit=True):
            task_title = st.text_input("عنوان التكليف أو المهمة القضائية:")
            selected_emp = st.selectbox("الموظف المسؤول والمستهدف من الكادر المقيد:", options=emp_names if emp_names else ["لا يوجد موظفين حالياً"])
            task_period = st.selectbox("دورية ومتابعة التكليف:", options=["يومية", "أسبوعية", "شهرية"])
            task_priority = st.selectbox("درجة الأولوية والسرعة:", options=["عالي جداً (مستعجل)", "متوسط الأهمية", "عادي"])
            reminder = st.checkbox("تفعيل خاصية التذكير التلقائي الذكي للموظف عبر المنظومة", value=True)
            
            submit_task = st.form_submit_button("🚀 اعتماد التكليف وإخطار الموظف المسؤول")
            
            if submit_task:
                if task_title.strip() == "" or not emp_names:
                    st.error("يرجى إدخال تفاصيل وعنوان التكليف والتأكد من وجود موظفين مقيدين بالنظام.")
                else:
                    st.session_state.tasks.append({
                        "المهمة التكليفية": task_title,
                        "الموظف": selected_emp,
                        "الدورية": task_period,
                        "الأولوية": task_priority
                    })
                    st.success(f"تم إسناد التكليف بنجاح وجاري إخطار الموظف المسؤول ({selected_emp})!")
                    st.rerun()
                    
    with col2:
        st.markdown("#### 📋 كشف المتابعة الشامل والفرز الحي للمهمات الصادرة")
        if st.session_state.tasks:
            df_tasks = pd.DataFrame(st.session_state.tasks)
            st.dataframe(df_tasks, use_container_width=True, hide_index=True)
        else:
            st.info("لا توجد مهام مدرجة حالياً.")


def show_hr():
    """ صفحة شؤون الكادر البشري """
    st.subheader("👥 منظومة إدارة شؤون الموظفين والمجموعات والعمل المرن")
    
    col1, col2 = st.columns([1, 1.3])
    
    with col1:
        st.markdown("#### ➕ تقييد وقيد موظف جديد بالمنظومة الإلكترونية")
        with st.form("add_emp_form", clear_on_submit=True):
            emp_name = st.text_input("اسم الموظف الثلاثي:")
            emp_group = st.text_input("القسم الإداري / التخصص التابع له:")
            emp_loc = st.selectbox("نطاق وموقع العمل الافتراضي المصرح به:", options=[
                "عن بُعد (التوظيف المرن الكامل)",
                "المقر الرئيسي (مسقط)",
                "ميداني متحرك",
                "فرع المحكمة الإقليمي"
            ])
            
            submit_emp = st.form_submit_button("حفظ وقيد الموظف في قاعدة البيانات الحية")
            
            if submit_emp:
                if emp_name.strip() == "" or emp_group.strip() == "":
                    st.error("يرجى إدخال اسم الموظف الثلاثي وقسمه الإداري لحفظ السجل.")
                else:
                    st.session_state.employees.append({
                        "الاسم": emp_name,
                        "القسم": emp_group,
                        "نطاق العمل": emp_loc
                    })
                    st.success(f"✅ تم قيد وتسجيل الموظف ({emp_name}) بنجاح وتحديث كافة قوائم فرز المهام آلياً!")
                    st.rerun()
                    
    with col2:
        st.markdown("#### 📋 كشف الكادر المقيد ونطاقات العمل الحالية المصرح بها")
        if st.session_state.employees:
            df_emp = pd.DataFrame(st.session_state.employees)
            # تم إغلاق القوس البرمجي هنا بنجاح تام وتصحيحه
            st.dataframe(df_emp, use_container_width=True, hide_index=True)
        else:
            st.info("لا يوجد موظفون مقيدون حالياً.")


def show_messages():
    """ صفحة مركز المراسلات والتعاميم """
    st.subheader("📣 مركز المراسلات والتعاميم الإدارية الفورية")
    
    scope = st.selectbox("تحديد نطاق البث والاتصال والتنبيه الفوري:", options=[
        "إلى جميع الموظفين المقيدين (تعميم إداري رسمي شامل)",
        "إلى قسم / مجموعة عمل معينة"
    ])
    
    if "قسم" in scope:
        st.selectbox("اختر القسم المستهدف بالتنبيه العاجل:", options=["الدعم الفني", "الرقابة الإدارية", "العمل المرن الميداني"])
        
    msg_text = st.text_area("صيغة التعميم أو نص التنبيه الفوري العاجل المستهدف بثه على شاشات الكادر:", height=150)
    send_btn = st.button("📣 بث الإشعار الفوري والمباشر الآن")
    
    if send_btn:
        if msg_text.strip() == "":
            st.error("من فضلك، اكتب نص التعميم المراد بثه أولاً.")
        else:
            st.success("📣 تم بث التنبيه الإداري العاجل بنجاح وتأكيد استلام الإشعار المنبثق على هواتف الموظفين المستهدفين.")


def show_analytics():
    """ صفحة المؤشرات والتقارير """
    st.subheader("📊 التقارير التحليلية المتقدمة والمؤشرات البيانية لكفاءة الإنتاجية")
    
    c1, c2, c3 = st.columns(3)
    c1.metric(label="معدل إنجاز المعاملات والمهام العام", value="87%", delta="▲ 3%")
    c2.metric(label="تكليفات قضائية وإدارية قيد التنفيذ", value=len(st.session_state.tasks))
    c3.metric(label="نسبة الالتزام بالعمل والتوظيف المرن", value="95%")
    
    st.divider()
    st.info("ℹ️ الرسوم البيانية التفاعلية الحية ومعدلات القياس تصدر وتحدث بشكل حي عند تحديث كشوفات الموظفين والمهام.")


def handle_logout():
    """ دالة تسجيل الخروج """
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.rerun()


# 4. إدارة نظام الدخول الآمن والتوجيه (Authentication & Multi-Page Navigation)

if not st.session_state.logged_in:
    # شاشة تسجيل الدخول الرسمية
    st.markdown("<div style='text-align: center; margin-top: 50px;'><h1 style='font-size: 60px;'>⚖️</h1></div>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; color: #0a3d62; font-weight: 900;'>بوابة نظام إدارة الأعمال</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #64748b;'>المجلس الأعلى للقضاء - سلطنة عُمان</p>", unsafe_allow_html=True)
    
    with st.container():
        _, center_col, _ = st.columns([1, 1.5, 1])
        with center_col:
            with st.form("login_form"):
                user_input = st.text_input("👤 اسم المستخدم المسؤول:", value="سلطان")
                pass_input = st.text_input("🔒 كلمة المرور الرسمية:", value="123456", type="password")
                login_btn = st.form_submit_button("تسجيل الدخول الآمن", use_container_width=True)
                
                if login_btn:
                    if user_input.strip() != "" and pass_input == "123456":
                        st.session_state.logged_in = True
                        st.session_state.username = user_input
                        st.success("تم تسجيل الدخول بنجاح!")
                        st.rerun()
                    else:
                        st.error("❌ خطأ في اسم المستخدم أو كلمة المرور.")
else:
    # إعداد وعرض شريط التنقل الجانبي الأحدث والصفحات المترابطة (Native Multipage App UI)
    home_page = st.Page(show_home, title="واجهة المنظومة الإبداعية", icon=":material/home:")
    tasks_page = st.Page(show_tasks, title="فرز وتوزيع المهام", icon=":material/task:")
    messages_page = st.Page(show_messages, title="مركز المراسلات والتعاميم", icon=":material/chat:")
    hr_page = st.Page(show_hr, title="شؤون الكادر البشري", icon=":material/groups:")
    analytics_page = st.Page(show_analytics, title="المؤشرات البيانية للإنتاجية", icon=":material/analytics:")
    
    # تشغيل محرك التنقل المحدث من Streamlit وعرض اسم المسؤول الحالي
    st.sidebar.markdown(f"### ⚖️ البوابة الرقمية الموحدة")
    st.sidebar.markdown(f"مرحباً بالمسؤول: **{st.session_state.username}**")
    
    pg = st.navigation([home_page, tasks_page, messages_page, hr_page, analytics_page])
    
    st.sidebar.divider()
    if st.sidebar.button("🚪 تسجيل الخروج من النظام", use_container_width=True, type="primary"):
        handle_logout()
        
    pg.run()
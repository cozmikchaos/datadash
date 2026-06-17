
from shiny.express import input, ui, render
from shiny import req
import shinyswatch

# Page Setup
ui.page_opts(

    theme=shinyswatch.theme.lux
)

# Fonts + Apple-style CSS
ui.head_content(
    ui.tags.link(
        rel="stylesheet",
        href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap"
    )
)

ui.head_content(
    ui.tags.style("""
        :root {
            --bg: #f5f5f7;
            --card: rgba(255,255,255,0.78);
            --text: #1d1d1f;
            --muted: #6e6e73;
            --accent: #0071e3;
            --border: rgba(0,0,0,0.08);
        }

        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;

            background:
                radial-gradient(
                    circle at top left,
                    rgba(0,113,227,0.03),
                    transparent 25%
                ),

                radial-gradient(
                    circle at top right,
                    rgba(175,82,222,0.03),
                    transparent 25%
                ),

                #f5f5f7;

            color: var(--text);
        }

        .container-fluid {
            max-width: 1500px;
            padding-left: 34px;
            padding-right: 34px;
        }

        .hero {
            text-align: center;
            padding: 72px 20px 52px;
        }

        .eyebrow {
            color: #0071e3;
            font-weight: 800;
            letter-spacing: 0.18em;
            text-transform: uppercase;
            font-size: 0.85rem;
            margin-bottom: 16px;
        }

        .hero-title {
            font-size: clamp(4rem, 8vw, 7rem);
            font-weight: 900;
            letter-spacing: -0.08em;
            line-height: 0.95;

            background: linear-gradient(
                180deg,
                #7ec8ff 0%,
                #2997ff 40%,
                #0071e3 100%
            );

            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;

            text-align: center;

            text-shadow:
                0 0 40px rgba(0,113,227,0.15);

            margin: 0 auto 20px;
        }

        .hero-subtitle {
            color: #6e6e73;
            font-size: 1.3rem;
            max-width: 850px;
            margin: auto;
            line-height: 1.7;
            font-weight: 500;
        }
        .hero-pill-row {
            display: flex;
            justify-content: center;
            gap: 12px;
            flex-wrap: wrap;
            margin-top: 30px;
        }

        .hero-pill {
            background: rgba(255,255,255,0.75);
            border: 1px solid var(--border);
            border-radius: 999px;
            font-weight: 700;
            color: var(--text);
            box-shadow: 0 8px 30px rgba(0,0,0,0.04);
            backdrop-filter: blur(22px);
        }

        .nav-tabs {
            border: none !important;
            justify-content: center;
            gap: 10px;
            margin-bottom: 36px;
            position: sticky;
            top: 10px;
            z-index: 999;
            background: rgba(245,245,247,0.72);
            backdrop-filter: blur(24px);
            padding: 12px;
            border-radius: 999px;
        }

        .nav-tabs .nav-link {
            border: none !important;
            border-radius: 999px !important;
            color: var(--muted) !important;
            font-weight: 800;
            padding: 12px 20px;
            transition: all 0.25s ease;
        }

        .nav-tabs .nav-link:hover {
            color: var(--text) !important;
            background: rgba(0,0,0,0.045);
        }

        .nav-tabs .nav-link.active {
            background: rgba(255,255,255,.85) !important;
            color: #1d1d1f !important;

            border: 1px solid rgba(0,0,0,.08) !important;

            box-shadow:
                0 4px 12px rgba(0,0,0,.05);

            backdrop-filter: blur(20px);
        }

        .section-heading {
            font-size: clamp(2.2rem, 4vw, 4rem);
            letter-spacing: -0.05em;
            font-weight: 900;
            margin: 20px 0 12px;
        }

        .section-subtitle {
            color: var(--muted);
            font-size: 1.12rem;
            max-width: 780px;
            line-height: 1.65;
            margin-bottom: 30px;
            font-weight: 500;
        }

        .card {
            border: 1px solid var(--border) !important;
            border-radius: 34px !important;
            background: var(--card) !important;
            backdrop-filter: blur(30px);
            -webkit-backdrop-filter: blur(30px);
            box-shadow:
                0 30px 80px rgba(0,0,0,0.08),
                inset 0 1px 0 rgba(255,255,255,0.7);
            overflow: hidden;
            transition: transform 0.32s ease, box-shadow 0.32s ease;
            margin-bottom: 24px;
        }

        .card:hover {
            transform: translateY(-7px);
            box-shadow:
                0 45px 100px rgba(0,0,0,0.12),
                inset 0 1px 0 rgba(255,255,255,0.8);
        }

        .card-header {
            background: transparent !important;
            border-bottom: none !important;
            color: var(--text) !important;
            font-weight: 900;
            font-size: 1.25rem;
            letter-spacing: -0.025em;
            padding: 28px 30px 10px !important;
        }

        .card-footer {
            background: transparent !important;
            border-top: 1px solid var(--border) !important;
            color: var(--muted) !important;
            font-size: 0.98rem;
            line-height: 1.75;
            padding: 22px 30px 28px !important;
            font-weight: 500;
        }

        img {
            width: calc(100% - 40px);
            margin: 18px 20px 24px;
            border-radius: 24px;
            box-shadow: 0 18px 50px rgba(0,0,0,0.10);
            transition: all 0.35s ease;
        }

        img:hover {
            transform: scale(1.015);
        }

        .home-card {
            background: rgba(255,255,255,0.74);
            border: 1px solid var(--border);
            border-radius: 38px;
            padding: 44px;
            box-shadow: 0 30px 90px rgba(0,0,0,0.08);
            backdrop-filter: blur(30px);
            margin-bottom: 34px;
        }

        .home-card h3 {
            font-size: 2.3rem;
            font-weight: 900;
            letter-spacing: -0.04em;
            margin-bottom: 18px;
        }

        .home-card p {
            color: var(--muted);
            font-size: 1.08rem;
            line-height: 1.85;
            font-weight: 500;
        }

        .kpi-grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 20px;
            margin: 18px 0 40px;
        }

        .kpi {
            border-radius: 30px;
            background: rgba(255,255,255,0.74);
            border: 1px solid var(--border);
            padding: 30px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.06);
            backdrop-filter: blur(25px);
        }

        .kpi-number {
            font-size: 2.8rem;
            font-weight: 900;
            letter-spacing: -0.06em;
            color: var(--text);
        }

        .kpi-label {
            color: var(--muted);
            font-weight: 800;
            margin-top: 6px;
        }

        .irs-bar {
            background: var(--accent) !important;
        }

        .irs-handle {
            border-color: var(--accent) !important;
        }

        .irs-single {
            background: var(--text) !important;
        }

        .footer {
            text-align: center;
            color: var(--muted);
            padding: 45px 0 30px;
            font-weight: 600;
        }

        @media (max-width: 900px) {
            .kpi-grid {
                grid-template-columns: 1fr;
            }

            .container-fluid {
                padding-left: 18px;
                padding-right: 18px;
            }

            .hero {
                padding-top: 44px;
            }
        }
    """)
)

# Hero
ui.div(
    ui.div("NCSSM SRIP • Public Health Analytics", class_="eyebrow"),
    ui.div("Burke County Mortality Data Dash", class_="hero-title"),
  
    
    class_="hero"
)

# Navigation
with ui.navset_tab(id="tabs"):

    with ui.nav_panel("Home"):

        ui.div(
            ui.h3("Welcome to the Data Dash!"),
            ui.p("The Burke County Health Department Mortality Data Dash was made through the NCSSM Summer Research and Innovation Program (SRIP). Through extensive analysis of datasets provided by the Burke County Health Department as well as mentors from NC State University, numerous visualizations and graphs have been derived through careful research and exploration."),
            ui.p("With over 88,000 residents (Source: Census.gov), Burke County, North Carolina boasts a diverse, ever-changing population that brings attention to the underlying patterns in its population. Specifically, the relationships between mortality and age, gender, and race bring attention to trends that are often overlooked."),
            ui.p("The Data Dash serves as a looking glass into a variety of factors, ranging from seasonality to demographic trends, all pointing towards how dynamic mortality has shown to be, specifically from 2020-2025."),
            ui.p("Feel free to explore the depths of this resource and enter a gateway toward a deeper understanding of Burke County."),
            class_="home-card"
        )

        ui.div(
            ui.div(
                ui.div("7,688", class_="kpi-number"),
                ui.div("Residents represented", class_="kpi-label"),
                class_="kpi"
            ),
            ui.div(
                ui.div("6", class_="kpi-number"),
                ui.div("Years of analysis", class_="kpi-label"),
                class_="kpi"
            ),
            ui.div(
                ui.div("4", class_="kpi-number"),
                ui.div("Research focus areas", class_="kpi-label"),
                class_="kpi"
            ),
            class_="kpi-grid"
        )

    with ui.nav_panel("Analyzing Age"):

        ui.div("Age and mortality patterns", class_="section-heading")
        ui.div(
            "Explore how age at death shifts across months, years, and major causes of death.",
            class_="section-subtitle"
        )

        with ui.layout_columns(col_widths=(6, 6, 6, 6)):

            with ui.card():
                ui.card_header("Age At Death by Months (5 year average)")
                ui.img(src="Age At Death by Months (5 year average).png")
                ui.card_footer("This 2D Histogram shows how deaths cluster in certain months, based on the average mortality over 2020-2025. It particularly brings attention to the relationship between age and month as these deaths occur.")

            with ui.card():
                ui.card_header("Smoothed Age at Death Density by Month")
                ui.img(src="Smoothed Age at Death Density by Month from 2020 to 2025.png")
                ui.card_footer("Perhaps an even more fascinating take on the previous topic explores the progression of death over the months for the ages based on smoothed density.")

            with ui.card():
                ui.card_header("Distribution of Nutritional Deficiency Deaths Based on Age")
                ui.img(src="nutold.png")
                ui.card_footer("Via the analysis of 45 death cases in Burke County connected to Nutritional Deficiency, it can be seen that a large portion of deaths are attributed to those of an age of 85+ years. For lower ages however, there is a larger share in these deaths, highlighting the difference in distribution.")

            imglist = [
                "www/ad20.png",
                "www/ad21.png",
                "www/ad22.png",
                "www/ad23.png",
                "www/ad24.png",
                "www/ad25.png"
            ]

            with ui.card():
                ui.card_header("Age Distribution at Death By Major Cause Over the Years")

                ui.input_slider(
                    "img_index",
                    "Select Year (2020 - 2025)",
                    min=20,
                    max=25,
                    value=20,
                    step=1,
                    sep=""
                )

                @render.image
                def display():
                    req(input.img_index())
                    selected_i = input.img_index() - 20
                    return {
                        "src": imglist[selected_i],
                        "width": "100%"
                    }

                ui.card_footer("The Violin Plots above illustrate not only the magnitude of each of the major causes for the ages, but it also provides other significant statistical points like the median and range.")
            with ui.card():
                    ui.card_header("Leading Causes Across Life Stages")
                    ui.img(src="causage.png")
                    ui.card_footer("This graph shows how the leading causes of death change across the different age groups using the data from 2020-2025.")
            with ui.card():
                    ui.card_header("Specific Causes Across Age Groups")
                    ui.img(src="causheat.png")
                    ui.card_footer("This heatmap shows the top causes of death for each age group of adults as a percentage.")
        
    with ui.nav_panel("Analyzing Gender"):

        ui.div("Gender and mortality patterns", class_="section-heading")
        ui.div(
            "Compare mortality across female and male populations in Burke County.",
            class_="section-subtitle"
        )

        with ui.layout_columns(col_widths=(6, 6)):

            with ui.card():
                ui.card_header("Heart Disease for Burke County Females")
                ui.img(src="hd_deathsF.png")
                ui.card_footer("Over the years, the moving average of female deaths for Heart Disease show a rather cyclical pattern similar to a sinusoidal wave. This calls into question the presence of a seasonal effect on the variance in heart disease deaths based on gender.")

            with ui.card():
                ui.card_header("Heart Disease for Burke County Males")
                ui.img(src="hd_deathsM.png")
                ui.card_footer("The cyclical pattern seen for females certainly is not prominent in the visualization of Heart Disease for males, however the moving average can be seen to slightly increase over time.")

    with ui.nav_panel("Analyzing Race"):


        ui.div("Race and mortality patterns", class_="section-heading")
        ui.div(
            " .",
            class_="section-subtitle"
        )

        with ui.card():
            ui.card_header("Race Analysis")
            ui.p(
                "(coming soon) Take a look at how race affects the mortality patterns in Burke County.",
                style="padding: 30px; color: #6e6e73; font-size: 1.1rem; font-weight: 500;"
            )

    with ui.nav_panel("Further Exploration"):

        ui.div("Seasonality and cause-specific exploration", class_="section-heading")
        ui.div(
            "Explore COVID-19, Pneumonia, Influenza, and seasonal patterns using normalized comparisons and regression-based analysis.",
            class_="section-subtitle"
        )

        with ui.layout_columns(col_widths=(6, 6)):

            with ui.card():
                ui.card_header("Pneumonia & Influenza vs COVID-19")
                ui.img(src="pneumcov.png")
                ui.card_footer("Interestingly, the end of the COVID-19 Pandemic seems to be characterized by a rise in Pneumonia and Influenza cases in Burke County. Now, the graph above is normalized using the z-score method, which essentially standardizes the scale using a mean of 0 and a standard deviation of 1.")

            with ui.card():
                ui.card_header("Seasonality Scatter Influenza and Pneumonia")
                ui.img(src="infseas.png")
                ui.card_footer("The patterns for Influenza and Pneumonia extend into seasonality as well. Especially for the spring/summer months, there is a decrease in death counts compared to winter months. The Poisson Regression model shows a 36.9% association of seasonality (Pseudo R-squared) with the changes in Pneumonia and Influenza cases.")
            with ui.card():
                ui.card_header("Unemployment vs Mental Disorder Deaths")
                ui.img(src="ment.png")
                ui.card_footer("This graph lays out how mental disorder deaths from known physiological conditions have undergone changes alongside the changing unemployment rate in Burke County. Specifically, ")
   
            



ui.div(
    "NCSSM Summer Research & Innovation Program • Burke County Health Department • 2026",
    class_="footer"
)




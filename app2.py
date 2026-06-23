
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
ui.tags.script("""
document.addEventListener("DOMContentLoaded", function(){

    document.addEventListener("click", function(e){

        const clickedImg = e.target.closest(".card img");
        const card = e.target.closest(".card");

        if(card){

            const img = clickedImg || card.querySelector("img");
            const footer = card.querySelector(".card-footer");

            if(img){
                document.getElementById("lightbox-img").src = img.src;
            }

            if(footer){
                document.getElementById("lightbox-caption").innerHTML =
                    footer.innerHTML;
            }

            document.getElementById("lightbox").style.display = "flex";
        }
    });

    document.getElementById("lightbox")
    .addEventListener("click", function(e){

        if(e.target === this){
            this.style.display = "none";
        }
    });

    document.getElementById("close-lightbox")
    .addEventListener("click", function(e){

        e.stopPropagation();

        document.getElementById("lightbox").style.display = "none";
    });

});
""")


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

        /* NEW SCROLL LOCK CONTAINER: Holds the layout at the top */
        .scroll-lock-nav-bar {
            position: fixed !important;
            top: 0;
            left: 0;
            right: 0;
            z-index: 9999;
            padding: 16px 0;
            display: flex;
            justify-content: center;
            width: 100%;
            background: rgba(245, 245, 247, 0.4);
            backdrop-filter: blur(15px);
            -webkit-backdrop-filter: blur(15px);
        }

        /* Adjusted nav-tabs to sit inside the sticky container block safely */
        .nav-tabs {
            border: none !important;
            justify-content: center;
            gap: 10px;
            margin-bottom: 0px !important;
            background: rgba(245,245,247,0.72);
            backdrop-filter: blur(24px);
            padding: 12px;
            border-radius: 999px;
            width: fit-content;
            margin: 0 auto !important;
            box-shadow: 0 8px 32px rgba(0,0,0,0.04);
        }

        /* NEW CONTENT LAYOUT WRAPPER: Pushes titles out from beneath navigation bar */
        .app-view-container {
            padding-top: 130px !important;
        }

        .hero {
            text-align: center;
            padding: 20px 20px 52px; /* Adjusted top padding */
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

            .app-view-container {
                padding-top: 140px !important;
            }
            
            .hero {
                padding-top: 20px;
            }
        }
      
        .lightbox {
            display:none;
            position:fixed;
            inset:0;
            background:rgba(0,0,0,.85);
            z-index:99999;
            justify-content:center;
            align-items:center;
        }

        #lightbox-img{
            width:100%;
            max-height:75vh;
            object-fit:contain;
            margin-bottom:20px;
        }

        #lightbox-caption{
            font-size:1.1rem;
            line-height:1.8;
            color:#1d1d1f;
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
            ui.p("The Burke County Health Department Mortality Data Dash was made through the NCSSM Summer Research and Innovation Program (SRIP). Through extensive analysis of datasets provided by the Burke County Health Department as well as through support mentors from NC State University, numerous visualizations and graphs have been derived through careful research and exploration."),
            ui.p("With over 88,000 residents (Source: Census.gov), Burke County, North Carolina boasts a diverse, ever-changing population that brings attention to the underlying patterns in its population. Specifically, the relationships between mortality and age, gender, and race reflect trends that are often overlooked."),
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
                ui.div("5", class_="kpi-number"),
                ui.div("Research focus areas", class_="kpi-label"),
                class_="kpi"
            ),
            class_="kpi-grid"
        )
    with ui.nav_panel("General"):


        ui.div("Overview of Research Information", class_="section-heading")
        ui.div(
            "Dive into a generalized outlook for the research on mortality in Burke County",
            class_="section-subtitle"
        )
        with ui.card():
                       
                        ui.img(src="break.png")
                        ui.card_footer("This graph visualizes the leading causes of death in Burke County from 2020-2025. The leading causes for mortality are diseases of the circulatory system and neoplasms.")
        with ui.layout_columns(col_widths=(6, 6)):
                    
                    with ui.card():
                      
                        ui.img(src="base52.png")
                        ui.card_footer("This graph shows the top ten specific causes of death for the years of 2020-2025 and its contribution to the total mortality percentage. The leading cause is ischemic heart disease which has accounted for 907 deaths at 11.9% of total mortality.")
                    img = [
                        "www/ca20.png",
                        "www/ca21.png",
                        "www/ca22.png",
                        "www/ca23.png",
                        "www/ca24.png",
                        "www/ca25.png"
                    ]

                    with ui.card(style="overflow: hidden;"):
                        

                        ui.input_slider(
                            "ind",
                            "Select Year (2020 - 2025)",
                            min=20,
                            max=25,
                            value=20,
                            step=1,
                            sep=""
                        )

                        @render.image
                        def dis():
                            req(input.ind())
                            selected_i = input.ind() - 20
                            return {
                                "src": img[selected_i],
                                "width": "100%",
                                "height": "auto",
            
                                "style": "max-height: 55vh; object-fit: contain; display: block; margin: 0 auto;"
                            }

                        ui.card_footer("Diseases of the circulatory system and neoplasms (cancer) account for the largest share of deaths.")   
                    with ui.card():
                            
                            ui.img(src="vol.png")
                            ui.card_footer("Take a look at the top drivers of change in mortality trends across the years. Red values indicate an increase in mortality, blue values indicate a decrease. COVID-19 stands as an important driver of increased disease 2020-2021 and decreased death trends in 2021-2022 and 2022-2023. Current drivers of increased deaths from 2024-2025 include heart, digestive, and mental/behavioral diseases.")  
                    with ui.card():
                            
                            ui.img(src="neo.png")
                            ui.card_footer("Neoplasms associated with respiratory and intrathoracic organs (27.2%) and neoplasms associated with digestive organs (24.9%) account for the largest share of deaths among deaths by neoplasms.")        

    with ui.nav_panel("Analyzing Age"):

        ui.div("Age and Mortality Patterns", class_="section-heading")
        ui.div(
            "Explore how age at death shifts across months, years, and major causes of death.",
            class_="section-subtitle"
        )
        with ui.card():
            
            ui.img(src="age.png")
            ui.card_footer("The average age at death for Burke County (72.8) is lower than the national average of 79.0 (2024).")
        with ui.card():
                    
                    ui.img(src="ageg.png")
                    ui.card_footer("External causes (accidents, suicides, etc.) account for the largest share of deaths among younger generations, with circulatory diseases and neoplasms (cancer) increasing among older generations.")
       

        imglist = [
            "www/ga20.png",
            "www/ga21.png",
            "www/ga22.png",
            "www/ga23.png",
            "www/ga24.png",
            "www/ga25.png"
        ]
    
        with ui.card(style="overflow: hidden;"):
            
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
                    "width": "100%",
                    "height": "auto",
                    "style": "max-height: 55vh; object-fit: contain; display: block; margin: 0 auto;"
                }

            ui.card_footer("The violin plots above illustrate not only the magnitude of each of the major causes for the ages, but it also provides other significant statistical points like the median and range. External causes of morbidity show a larger range, and a lower median range of 42-55,  than other causes with median ranges falling typically above 65.")

        with ui.card():
            
            ui.img(src="roll.png")
            ui.img(src="jelly.png")
            ui.card_footer("This graph visualizes the distribution of deaths by age across 2020-2025 using smoothed density, where the color bar shows the number of deaths per month per age, smoothed across neighboring months and ages. In combination, the plots appear to suggest a cyclical pattern with a greater number of deaths typically present during the winter months, between 2020-2023.")

        with ui.card():
                
                ui.img(src="caus.png")
                ui.card_footer("This visual shows the percent of deaths by cause for 3 different age groups. 78% of deaths within ages 18-34 are due to accidental poisoning by and exposure to noxious substances.")
        with ui.layout_columns(col_widths=(6, 6, 6, 6)):

            
            with ui.card():
                   
                    ui.img(src="causage.png")
                    ui.card_footer("This graph shows how the leading causes of death change across the different age groups using the data from 2020-2025.")
            with ui.card():
                
                ui.img(src="nutold.png")
                ui.card_footer("Via the analysis of death cases connected to Nutritional Deficiency, it can be seen that a large portion of deaths are attributed to those of an age of 85+ years. For lower ages however, there is a larger share in these deaths, highlighting the difference in distribution. It is important to note that this is not limited to malnutrition; other nutritional deficiencies include thiamine deficiency, and other vitamins and minerals.")
       
        
    with ui.nav_panel("Analyzing Gender"):

        ui.div("Gender and Mortality Patterns", class_="section-heading")
        ui.div(
            "Compare mortality across female and male populations in Burke County.",
            class_="section-subtitle"
        )
        with ui.card():
                
                ui.img(src="gendeath.png")
                ui.card_footer("There is not significant variation in the deaths by gender over time, with death counts hovering between 600 and 700 for each gender every year.")
        with ui.layout_columns(col_widths=(6, 6)):

    
            with ui.card():
                    
                    ui.img(src="premat.png")
                    ui.card_footer("Males appeared to have significantly more premature deaths (age 75 and younger) than females from 2020-2025 with 58.2% of male deaths occurring prematurely compared to 43.6% of female deaths. The average age at death for males in Burke County (70.1) is lower than the national average of 76.5 (2024). The average age at death for females males in Burke County (75.6) is lower than the national average of 81.4 (2024).")
            with ui.card():
                    
                    ui.img(src="causgen.png")
                    ui.card_footer("External causes (accidents, suicides, etc.) accounted for more deaths in males than females while nervous system related causes accounted for more deaths in females.")

            with ui.card():
                
                ui.img(src="hd_deathsF.png")
                ui.card_footer("Over the years, the moving average of female deaths for Heart Disease show a rather cyclical pattern similar to a sinusoidal wave. This calls into question the presence of a seasonal effect on the variance in heart disease deaths based on gender.")

            with ui.card():
               
                ui.img(src="hd_deathsM.png")
                ui.card_footer("The cyclical pattern seen for females certainly is not prominent in the visualization of Heart Disease for males, however the moving average can be seen to slightly increase over time.")
    
    with ui.nav_panel("Analyzing Race"):


        ui.div("Race and Mortality Patterns", class_="section-heading")
        ui.div(
            "Take a look at how race and ethnicity can be related to mortality trends.",
            class_="section-subtitle"
        )
        with ui.card():
                      
                        ui.img(src="tab.png")
                        ui.card_footer("White is the most common race in Burke County according to the 2025 Census, accounting for 79.0% of the population. Hispanic and Black follow with 6.6% and 6.4%, respectively.")
        with ui.card():
                       
                        ui.img(src="race.png")
                        ui.card_footer("Circulatory causes and neoplasms account for the highest percentage of deaths regardless of race/ethnicity with higher percentages for Black people and White people. External causes (accidents, suicides, etc.) accounted for a significantly higher percentage of deaths among Hispanic people compared to other races/ethnicities.")
        with ui.card():
                       
                        ui.img(src="racage.png")
                        ui.card_footer("Circulatory causes and neoplasms account for the highest percentage of premature deaths (age 75 and younger) regardless of race/ethnicity with higher percentages for Black people and White people. External causes (accidents, suicides, etc.) accounted for a significantly higher percentage of premature deaths among Hispanic people compared to other races/ethnicities.")
        with ui.layout_columns(col_widths=(6, 6)):
                
                with ui.card():
                       
                        ui.img(src="premra.png")
                        ui.card_footer("The highest percentage of premature deaths (age 75 and younger) occurred in Hispanic people (80.2%) and the lowest percentage of premature deaths occurred in White people (49.9%).")

    with ui.nav_panel("Analyzing Mental Conditions"):


        ui.div("Mortality and Mental Health/Mental Disorders", class_="section-heading")
        ui.div(
            "Interpret how mental health and mental disorders ties into mortality patterns.",
            class_="section-subtitle"
        )
        with ui.layout_columns(col_widths=(6, 6)):
            with ui.card():
                
                ui.img(src="ment.png")
                ui.card_footer("This graph compares trends in unemployment alongside the trends in mental health disorder from known physiological conditions. As the unemployement rate decreases, the number of mental health death cases, which actually seem to fluctuate, decrease with the overal trend. Further testing is required to establish whether this relationship is statistically significant.")
            with ui.card():
               
                ui.img(src="suiage.png")
                ui.card_footer("Through the histogram visualization above, it can be seen that there is a bimodal distribution in the age of individuals who died by suicide. The two peaks present are ranges 25-29 and 60-64.")


            with ui.card():
               
                ui.img(src="sui.png")
                ui.card_footer("This stacked bar chart shows a breakdown by race and gender of Suicide deaths over 2020-2025. The distribution is largely reflective of the higher White population, but a noticeable trend of increased suicides among men than women appear each year.")

            with ui.card():
               
                ui.img(src="acc.png")
                ui.card_footer("This stacked bar chart shows a breakdown by race and gender of Accidental poisoning/exposure (substance abuse) deaths over 2020-2025. The distribution is largely reflective of the higher White population, but it displays a relatively higher proportion of Black, Non-Hispanic deaths than the population breakdown. Furthermore, from 2020-2024, there is an increased number of deaths among males than females.")

    with ui.nav_panel("Analyzing Respiratory Conditions"):

        ui.div("Exploration of Pneumonia and Influenza", class_="section-heading")
        ui.div(
            "Understand how other patterns like seasonality factor into the mortality for pneumonia and influenza.",
            class_="section-subtitle"
        )

        with ui.layout_columns(col_widths=(6, 6)):

            with ui.card():
                
                ui.img(src="pneumcov.png")
                ui.card_footer("The end of the COVID-19 Pandemic seems to be characterized by a rise in Pneumonia and Influenza death cases in Burke County. The graph above is normalized using the z-score method, which essentially standardizes the scale using a mean of 0 and a standard deviation of 1. This works to show how far each monthly count is away from the average, highlighting the overall trend in deaths for both diseases.")

            with ui.card():
                
                ui.img(src="infseas.png")
                ui.card_footer("The patterns for Influenza and Pneumonia extend into seasonality as well. Especially for the spring/summer months, there is a decrease in death counts compared to winter months. The Poisson Regression model shows a 36.9% association of seasonality (Pseudo R-squared) with the changes in Pneumonia and Influenza death cases.")
    with ui.nav_panel("The Lab"):
        


        with ui.card():

            ui.head_content(
                ui.HTML(
                    "<style>"
                    "body, .container-fluid { padding: 0 !important; margin: 0 !important; }"
                    ".html-fill-container { height: 100% !important; }"
                    "</style>"
                ) 
            )

            # Embed your live Plotly dashboard URL here
            ui.HTML(
                '<iframe src="https://burke-county-mortality-trend-analysis.onrender.com/" '
                'style="width:100%; height:6800px; border:none;"></iframe>'
            )
                

    

       
   
ui.div(
    ui.div(
        ui.tags.button(
            "✕",
            id="close-lightbox",
            style="""
            position:absolute;
            top:20px;
            right:25px;
            font-size:2rem;
            border:none;
            background:none;
            cursor:pointer;
            z-index:100000;
            """
        ),

        ui.img(id="lightbox-img"),
        ui.div(id="lightbox-caption"),

        style="""
        background:white;
        padding:30px;
        border-radius:24px;
        max-width:1200px;
        width:95%;
        position:relative;
        """
    ),
    id="lightbox",
    class_="lightbox"
)

ui.div(
    "NCSSM Summer Research & Innovation Program • Burke County Health Department • 2026",
    class_="footer"
)




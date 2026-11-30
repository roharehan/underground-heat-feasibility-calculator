
"""
UNDERGROUND HEAT FEASIBILITY CALCULATOR
Version 5.0

Independent educational tool for preliminary assessment
of underground geothermal heat-exchanger panels.

Run:
    streamlit run app.py

This is a capacity and energy screening model,
not a transient ground simulation or engineering design.
"""

import math
from html import escape

import altair as alt
import pandas as pd
import streamlit as st


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Underground Heat | Feasibility Calculator",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ============================================================
# CUSTOM DESIGN
# ============================================================

st.markdown(
    """
<style>

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stHeader"] {
    background: #F5F8FC !important;
}

[data-testid="stMainBlockContainer"] {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #122B42 !important;
    letter-spacing: -.025em;
}

.stApp p,
.stApp label {
    color: #2B4359;
}

[data-testid="stNumberInput"] input {
    background: #FFFFFF !important;
    color: #152F47 !important;
}

[data-testid="stNumberInput"] button {
    background: #EDF3F8 !important;
    color: #152F47 !important;
}

[data-testid="stSelectbox"] > div > div {
    background: #FFFFFF !important;
    color: #152F47 !important;
}

[data-testid="stSelectbox"] * {
    color: #152F47 !important;
}

[data-testid="stExpander"] {
    background: white !important;
    border: 1px solid #DCE5ED !important;
    border-radius: 13px !important;
}

[data-testid="stExpander"] summary {
    background: white !important;
    color: #18374E !important;
}

[data-testid="stExpander"] summary * {
    color: #18374E !important;
}

[data-testid="stExpander"] p,
[data-testid="stExpander"] li {
    color: #2B4359 !important;
}

[data-testid="stExpander"] code {
    background: #EAF1F6 !important;
    color: #163A54 !important;
}

[data-testid="stDownloadButton"] button {
    background: #087F73 !important;
    color: white !important;
    border: none !important;
    border-radius: 10px;
    font-weight: 650;
}

[data-testid="stDownloadButton"] button * {
    color: white !important;
}

[data-testid="stDownloadButton"] button:hover {
    background: #06695F !important;
}

#MainMenu,
footer {
    visibility: hidden;
}

/* Header */

.hero {
    background: linear-gradient(
        115deg,
        #123D50 0%,
        #0A716A 100%
    );
    border-radius: 19px;
    padding: 35px 38px;
    margin-bottom: 34px;
    box-shadow: 0 12px 28px rgba(16,56,74,.10);
}

.hero .eyebrow {
    font-size: 11px;
    letter-spacing: .15em;
    color: #B4E9DB;
    font-weight: 750;
}

.hero h1 {
    color: white !important;
    font-size: 36px;
    font-weight: 770;
    margin: 13px 0 15px;
}

.hero p {
    color: #E0F3F0 !important;
    font-size: 15px;
    line-height: 1.7;
    max-width: 850px;
    margin: 0;
}

/* Sections */

.section {
    color: #122B42;
    font-size: 21px;
    font-weight: 770;
    margin: 28px 0 7px;
}

.subtitle {
    color: #647C90;
    font-size: 13px;
    margin-bottom: 16px;
    line-height: 1.6;
}

/* Metrics */

.kpi {
    background: white;
    border: 1px solid #DCE7EF;
    border-radius: 16px;
    padding: 22px 20px;
    min-height: 145px;
}

.kpi .label {
    font-size: 12px;
    color: #61778B;
    font-weight: 680;
}

.kpi .value {
    color: #102B42;
    font-size: 32px;
    font-weight: 800;
    margin: 12px 0 8px;
}

.kpi .foot {
    color: #6C8193;
    font-size: 11px;
    line-height: 1.5;
}

.kpi.green {
    background: #ECF9F5;
    border-color: #B8E4D7;
}

.kpi.green .value {
    color: #087D68;
}

.kpi.blue {
    background: #F0F6FC;
    border-color: #CDDFF0;
}

.kpi.blue .value {
    color: #245D96;
}

/* Everyday cards */

.explain {
    background: white;
    border: 1px solid #DCE7EF;
    border-radius: 16px;
    padding: 23px;
    min-height: 190px;
}

.explain .symbol {
    font-size: 26px;
    color: #0D8C7E;
    font-weight: 800;
}

.explain .number {
    font-size: 34px;
    font-weight: 800;
    color: #122B42;
    margin: 12px 0 6px;
}

.explain .label {
    font-size: 14px;
    font-weight: 740;
    color: #18364D;
    margin-bottom: 8px;
}

.explain .description {
    font-size: 12px;
    line-height: 1.65;
    color: #687E90;
}

/* Information boxes */

.info-box {
    background: #EBF7F4;
    border: 1px solid #C7E7DF;
    border-radius: 13px;
    padding: 17px 20px;
    margin: 14px 0;
    color: #1A504B;
    font-size: 14px;
    line-height: 1.75;
}

.warning-box {
    background: #FFF5E9;
    border: 1px solid #F3DEC2;
    border-radius: 13px;
    padding: 15px 18px;
    margin: 12px 0;
    color: #84511C;
    font-size: 13px;
    line-height: 1.7;
}

.pill {
    display: inline-block;
    border-radius: 25px;
    padding: 8px 13px;
    background: #DDF4E9;
    color: #17664C;
    font-size: 12px;
    font-weight: 740;
    margin-bottom: 12px;
}

.pill.warning {
    background: #FFF0DC;
    color: #985A19;
}

/* Progress */

.progress-track {
    height: 12px;
    background: #E6EDF3;
    border-radius: 20px;
    overflow: hidden;
    margin: 14px 0;
}

.progress-fill {
    height: 100%;
    background: linear-gradient(
        90deg,
        #138E80,
        #47C3A9
    );
    border-radius: 20px;
}

.footer-note {
    color: #7890A2;
    font-size: 12px;
    margin: 20px 0;
    line-height: 1.6;
}

</style>
""",
    unsafe_allow_html=True,
)


# ============================================================
# HELPERS
# ============================================================

def html(content):
    st.markdown(
        content,
        unsafe_allow_html=True,
    )


def section(title, subtitle=""):
    html(
        f'<div class="section">{escape(title)}</div>'
    )

    if subtitle:
        html(
            f'<div class="subtitle">'
            f'{escape(subtitle)}'
            f'</div>'
        )


def card(label, value, foot="", style=""):
    html(
        f'<div class="kpi {style}">'
        f'<div class="label">{escape(label)}</div>'
        f'<div class="value">{escape(str(value))}</div>'
        f'<div class="foot">{escape(foot)}</div>'
        '</div>'
    )


def comparison_card(symbol, value, label, description):
    html(
        '<div class="explain">'
        f'<div class="symbol">{escape(symbol)}</div>'
        f'<div class="number">{escape(str(value))}</div>'
        f'<div class="label">{escape(label)}</div>'
        f'<div class="description">'
        f'{escape(description)}'
        '</div></div>'
    )


def calculate_system(
    target_kw,
    wall_m2,
    panel_area,
    flux,
    derating,
    packing,
    cop,
    mode,
    existing_panels,
):
    """
    Calculate preliminary panel and heat-pump capacity.

    target_kw:
        Rated or proposed useful heat-pump output.

    Annual building demand is handled separately.

    Source-side heat capacity can exceed what the
    specified heat pump can accept. Excess source-side
    capacity is not counted as useful building heat.
    """

    source_fraction = 1 - 1 / cop

    per_panel_kw = (
        panel_area
        * flux
        * (1 - derating / 100)
        / 1000
    )

    required_source_kw = (
        target_kw * source_fraction
    )

    panels_needed = math.ceil(
        required_source_kw / per_panel_kw
    )

    panels_fitting = math.floor(
        wall_m2
        * packing / 100
        / panel_area
    )

    if mode == "Evaluate an existing installation":
        panels_selected = existing_panels

    else:
        panels_selected = min(
            panels_needed,
            panels_fitting,
        )

    # Actual installed source-side thermal capacity.
    source_available_kw = (
        panels_selected * per_panel_kw
    )

    # Maximum useful heating that source availability
    # could support at the assumed COP.
    source_limited_heating_kw = (
        source_available_kw / source_fraction
    )

    # The heat pump cannot deliver more than its
    # specified rated heating capacity.
    useful_capacity_kw = min(
        target_kw,
        source_limited_heating_kw,
    )

    # Only enough ground heat for actual useful heating
    # is counted in the operating energy balance.
    source_used_kw = (
        useful_capacity_kw * source_fraction
    )

    target_coverage_pct = (
        useful_capacity_kw / target_kw * 100
    )

    return {
        "panels_needed": panels_needed,
        "panels_fitting": panels_fitting,
        "panels_selected": panels_selected,
        "per_panel_kw": per_panel_kw,
        "source_available_kw": source_available_kw,
        "source_used_kw": source_used_kw,
        "source_limited_heating_kw": source_limited_heating_kw,
        "useful_capacity_kw": useful_capacity_kw,
        "target_coverage_pct": target_coverage_pct,
    }


# ============================================================
# HEADER
# ============================================================

html(
    '<div class="hero">'
    '<div class="eyebrow">'
    'THERMAL SYSTEMS · FEASIBILITY SCREENING'
    '</div>'
    '<h1>Underground Heat Feasibility Calculator</h1>'
    '<p>'
    'Explore how underground geothermal heat-exchanger '
    'panels could contribute to a building’s heating needs. '
    'Estimate panel requirements, evaluate available wall '
    'area, and compare useful heating and electricity use.'
    '</p>'
    '</div>'
)


# ============================================================
# 01 — BUILDING REQUIREMENTS
# ============================================================

section(
    "01 / Tell us about your building",
    "Enter the building's overall annual heating demand "
    "and the proposed geothermal system size.",
)

with st.container(border=True):

    a, b, c = st.columns(3)

    with a:

        demand_mwh = st.number_input(
            "Building annual heating demand (MWh/year)",
            min_value=0.1,
            max_value=100000.0,
            value=100.0,
            step=5.0,
            help=(
                "Total annual useful heating or hot-water "
                "demand of the building. The geothermal "
                "system may serve only part of this demand."
            ),
        )

    with b:

        wall_m2 = st.number_input(
            "Suitable underground wall area (m²)",
            min_value=0.0,
            max_value=1000000.0,
            value=150.0,
            step=10.0,
            help=(
                "Surface potentially suitable for panel "
                "installation, before any packing allowance."
            ),
        )

    with c:

        target_kw = st.number_input(
            "Geothermal heat-pump capacity (kW)",
            min_value=0.1,
            max_value=100000.0,
            value=25.0,
            step=5.0,
            help=(
                "Rated or proposed useful heating output "
                "of the heat pump connected to the panels. "
                "This is NOT the whole-building peak load."
            ),
        )

    d, e, f = st.columns(3)

    with d:

        operating_hours = st.number_input(
            "Assumed full-load operating hours/year",
            min_value=1,
            max_value=8760,
            value=2000,
            step=100,
            help=(
                "Illustrative equivalent full-load hours "
                "of the geothermal heat-pump system, "
                "not the entire building."
            ),
        )

    with e:

        tariff = st.number_input(
            "Electricity price ($/kWh)",
            min_value=0.0,
            max_value=5.0,
            value=0.15,
            step=0.01,
            format="%.2f",
        )

    with f:

        comparison = st.selectbox(
            "Compare heating with",
            [
                "Electric space heaters",
                "Electric water-heating elements",
            ],
        )


# ============================================================
# OPTIONAL BUILDING PEAK INPUT
# ============================================================

with st.expander(
    "Optional: Enter the whole-building peak heating load",
    expanded=False,
):

    building_peak_kw = st.number_input(
        "Whole-building peak heating load (kW)",
        min_value=0.0,
        max_value=100000.0,
        value=0.0,
        step=5.0,
        help=(
            "Optional. Enter only if the total building "
            "peak heating load is known. Leave at zero "
            "if unavailable. This is separate from the "
            "geothermal heat-pump capacity."
        ),
    )

    st.caption(
        "For hybrid systems, building peak demand can "
        "be substantially larger than the installed "
        "geothermal heat-pump capacity."
    )


# ============================================================
# INPUT CONSISTENCY
# ============================================================

# The whole-building energy consistency check should
# only use the whole-building peak, never the capacity
# of a geothermal system serving part of the building.

if building_peak_kw > 0:

    max_building_energy = (
        building_peak_kw * 8760 / 1000
    )

    if demand_mwh > max_building_energy:

        st.warning(
            "The entered annual building demand exceeds "
            "the maximum energy implied by the entered "
            "whole-building peak load over 8,760 hours. "
            "Please check the building inputs."
        )

# No whole-building peak is known:
# do not apply this check to geothermal capacity.


# ============================================================
# 02 — INSTALLATION MODE
# ============================================================

section(
    "02 / Choose your installation type",
    "Size a new installation or evaluate an installation "
    "with a known number of panels.",
)

mode = st.radio(
    "Calculation mode",
    [
        "Size a new installation",
        "Evaluate an existing installation",
    ],
    horizontal=True,
)

existing_panels = 0

if mode == "Evaluate an existing installation":

    existing_panels = st.number_input(
        "Number of installed geothermal panels",
        min_value=0,
        max_value=1000000,
        value=145,
        step=1,
    )

    st.caption(
        "The calculator uses this actual panel count "
        "instead of automatically selecting the minimum "
        "number needed for the heat pump."
    )


# ============================================================
# 03 — ADVANCED ASSUMPTIONS
# ============================================================

with st.expander(
    "03 / Advanced settings — Panel design and heat-pump performance",
    expanded=False,
):

    st.caption(
        "These are adjustable engineering assumptions, "
        "not verified long-term site performance."
    )

    a, b, c = st.columns(3)

    with a:

        panel_area = st.number_input(
            "Panel heat-exchanger area (m²)",
            min_value=0.1,
            max_value=10.0,
            value=0.98,
            step=0.01,
        )

        flux = st.slider(
            "Thermal extraction (W/m²)",
            min_value=50,
            max_value=200,
            value=150,
            step=5,
        )

    with b:

        derating = st.slider(
            "Thermal derating (%)",
            min_value=0,
            max_value=70,
            value=20,
            step=5,
        )

        packing = st.slider(
            "Wall packing efficiency (%)",
            min_value=30,
            max_value=100,
            value=85,
            step=5,
        )

    with c:

        cop = st.slider(
            "Heat-pump heating COP",
            min_value=2.0,
            max_value=6.0,
            value=4.0,
            step=0.1,
        )

        auxiliary_w = st.number_input(
            "Auxiliary electrical power per panel (W)",
            min_value=0.0,
            max_value=100.0,
            value=0.0,
            step=0.5,
        )


# ============================================================
# SYSTEM CALCULATIONS
# ============================================================

result = calculate_system(
    target_kw=target_kw,
    wall_m2=wall_m2,
    panel_area=panel_area,
    flux=flux,
    derating=derating,
    packing=packing,
    cop=cop,
    mode=mode,
    existing_panels=existing_panels,
)

panels_needed = result["panels_needed"]
panels_fitting = result["panels_fitting"]
panels_selected = result["panels_selected"]

source_available_kw = result["source_available_kw"]
source_used_kw = result["source_used_kw"]

useful_capacity_kw = result["useful_capacity_kw"]

target_coverage_pct = result["target_coverage_pct"]

source_fraction = 1 - 1 / cop


# ============================================================
# INSTALLED AREA CHECK
# ============================================================

installed_area_m2 = (
    panels_selected * panel_area
)

available_packed_area_m2 = (
    wall_m2 * packing / 100
)

layout_exceeds_area = (
    installed_area_m2 > available_packed_area_m2 + 1e-8
)

if mode == "Evaluate an existing installation":

    if layout_exceeds_area:

        st.warning(
            f"The entered {panels_selected:,} panels "
            f"require approximately {installed_area_m2:.1f} m² "
            "of panel-face area, which exceeds the "
            f"{available_packed_area_m2:.1f} m² available "
            "under your current packing assumption. "
            "The installed count is retained for analysis, "
            "but the area assumptions need checking."
        )


# ============================================================
# ANNUAL ENERGY CALCULATIONS
# ============================================================

# Maximum useful annual energy under the assumed
# full-load-equivalent operating duration.

annual_capacity_mwh = (
    useful_capacity_kw
    * operating_hours
    / 1000
)

annual_useful_mwh = min(
    demand_mwh,
    annual_capacity_mwh,
)

annual_coverage_pct = (
    annual_useful_mwh / demand_mwh * 100
)

# Electrical input to heat pump.

hp_electric_mwh = (
    annual_useful_mwh / cop
)

# Effective full-load hours for auxiliary power,
# reduced if useful heat is capped by annual demand.

if useful_capacity_kw > 0:

    effective_hours = (
        annual_useful_mwh
        * 1000
        / useful_capacity_kw
    )

else:

    effective_hours = 0

aux_electric_mwh = (
    panels_selected
    * auxiliary_w
    * effective_hours
    / 1_000_000
)

total_electric_mwh = (
    hp_electric_mwh
    + aux_electric_mwh
)

ground_heat_mwh = (
    annual_useful_mwh
    - hp_electric_mwh
)

avoided_electric_mwh = (
    annual_useful_mwh
    - total_electric_mwh
)

cost_difference_usd = (
    avoided_electric_mwh
    * 1000
    * tariff
)


# ============================================================
# APPLIANCE EQUIVALENTS
# ============================================================

if comparison == "Electric space heaters":

    heater_rating_kw = 2.0
    appliance_label = "Electric space-heater equivalents"

else:

    heater_rating_kw = 4.5
    appliance_label = "Water-heating element equivalents"

heater_equivalents = (
    useful_capacity_kw
    / heater_rating_kw
)


# ============================================================
# 04 — FEASIBILITY RESULTS
# ============================================================

section(
    "04 / Your feasibility results",
    "Estimated panel requirements and actual modeled "
    "capacity of the selected heat pump.",
)

if layout_exceeds_area:

    html(
        '<span class="pill warning">'
        'Installed panel count exceeds assumed wall capacity'
        '</span>'
    )

elif panels_selected >= panels_needed:

    html(
        '<span class="pill">'
        'Sufficient modeled source capacity'
        '</span>'
    )

else:

    html(
        '<span class="pill warning">'
        'Panel capacity limits heat-pump output'
        '</span>'
    )


a, b, c, d = st.columns(4)

with a:

    card(
        "Panels needed for heat pump",
        f"{panels_needed:,}",
        "Minimum estimated count at selected conditions.",
    )

with b:

    card(
        "Panels in modeled system",
        f"{panels_selected:,}",
        "Existing count or proposed installation.",
    )

with c:

    card(
        "Heat-pump capacity achievable",
        f"{target_coverage_pct:.1f}%",
        "Fraction of specified heat-pump rating.",
        "green",
    )

with d:

    card(
        "Annual building demand covered",
        f"{annual_coverage_pct:.1f}%",
        "Illustrative upper bound, not measured coverage.",
        "blue",
    )


if panels_selected < panels_needed:

    html(
        '<div class="warning-box">'
        f'The specified heat-pump rating is '
        f'<strong>{target_kw:.1f} kW</strong>, but the '
        f'modeled panels support approximately '
        f'<strong>{useful_capacity_kw:.1f} kW</strong> '
        'under the current thermal assumptions. '
        'Additional source capacity or a smaller heat pump '
        'would be needed to reach the target rating.'
        '</div>'
    )


# ============================================================
# 05 — EVERYDAY COMPARISONS
# ============================================================

section(
    "05 / What does this mean in everyday terms?",
    "Understanding the geothermal installation in terms "
    "of panels, heating capacity, and common appliances.",
)

a, b, c = st.columns(3)

with a:

    comparison_card(
        "▦",
        f"{panels_selected:,}",
        "Geothermal panels",
        (
            f"Approximately {installed_area_m2:.1f} m² "
            "of installed heat-exchanger panel area."
        ),
    )

with b:

    comparison_card(
        "♨",
        f"{useful_capacity_kw:.1f} kW",
        "Useful heating power",
        (
            f"The geothermal panels can supply up to "
            f"{source_available_kw:.1f} kW of source heat "
            "under the assumptions, while the heat pump "
            "limits useful delivered capacity."
        ),
    )

with c:

    comparison_card(
        "≈",
        f"{heater_equivalents:.1f}",
        appliance_label,
        (
            f"Comparable rated thermal power to "
            f"{heater_equivalents:.1f} electric heating "
            f"elements or appliances rated at "
            f"{heater_rating_kw:.1f} kW each."
        ),
    )


html(
    '<div class="info-box">'
    '<strong>In simple terms:</strong> '
    f'The modeled system contains '
    f'<strong>{panels_selected:,} geothermal panels</strong>. '
    f'These panels could support a heat pump delivering '
    f'approximately <strong>{useful_capacity_kw:.1f} kW</strong> '
    'of useful heating under the selected assumptions. '
    f'This corresponds to about '
    f'<strong>{heater_equivalents:.1f}</strong> '
    f'{escape(comparison.lower())} in rated heating power. '
    'This is a capacity comparison, not a guaranteed '
    'number of appliances that could be removed.'
    '</div>'
)


# ============================================================
# 06 — ANNUAL ENERGY AND SAVINGS
# ============================================================

section(
    "06 / Annual energy and potential savings",
    "Illustrative energy production and electrical input "
    "for the geothermal system.",
)

a, b, c, d = st.columns(4)

with a:

    card(
        "Useful heating supplied",
        f"{annual_useful_mwh:.1f}",
        "MWh/year · modeled annual upper bound.",
    )

with b:

    card(
        "Electricity consumed",
        f"{total_electric_mwh:.1f}",
        "MWh/year · heat pump plus auxiliaries.",
    )

with c:

    card(
        "Electricity avoided",
        f"{avoided_electric_mwh:.1f}",
        "MWh/year · vs. electric resistance heating.",
        "green",
    )

with d:

    card(
        "Electricity-cost difference",
        f"${cost_difference_usd:,.0f}",
        "USD/year · electricity-only comparison.",
        "blue",
    )


# ============================================================
# ENERGY BALANCE CHART
# ============================================================

left, right = st.columns(
    [1.25, 0.75],
    gap="large",
)

with left:

    st.subheader("Where the useful heating comes from")

    energy_df = pd.DataFrame(
        [
            {
                "Source": "Underground heat",
                "Energy": ground_heat_mwh,
            },
            {
                "Source": "Heat-pump electricity",
                "Energy": hp_electric_mwh,
            },
        ]
    )

    chart = (
        alt.Chart(energy_df)
        .mark_bar(
            size=45,
            cornerRadiusEnd=5,
        )
        .encode(
            x=alt.X(
                "Energy:Q",
                title="Energy (MWh/year)",
            ),
            y=alt.Y(
                "Source:N",
                title=None,
                sort=[
                    "Underground heat",
                    "Heat-pump electricity",
                ],
                axis=alt.Axis(labelLimit=190),
            ),
            color=alt.Color(
                "Source:N",
                scale=alt.Scale(
                    domain=[
                        "Underground heat",
                        "Heat-pump electricity",
                    ],
                    range=[
                        "#139184",
                        "#78A7D9",
                    ],
                ),
                legend=None,
            ),
            tooltip=[
                alt.Tooltip("Source:N"),
                alt.Tooltip(
                    "Energy:Q",
                    title="MWh/year",
                    format=".2f",
                ),
            ],
        )
        .properties(
            height=220,
            background="#FFFFFF",
        )
        .configure_axis(
            labelColor="#294257",
            titleColor="#294257",
            gridColor="#E5ECF2",
            domain=False,
        )
        .configure_view(stroke=None)
    )

    st.altair_chart(
        chart,
        use_container_width=True,
    )

    st.caption(
        "Heat-pump electrical input contributes to useful "
        "delivered heat. Auxiliary loads are included in "
        "the electricity comparison but not added to useful "
        "heating output."
    )


with right:

    st.subheader("Building demand coverage")

    progress = min(
        100,
        max(0, annual_coverage_pct),
    )

    html(
        '<div class="explain">'
        '<div class="label">'
        'Illustrative annual demand coverage ceiling'
        '</div>'
        f'<div class="number">{progress:.1f}%</div>'
        '<div class="progress-track">'
        f'<div class="progress-fill" '
        f'style="width:{progress:.2f}%"></div>'
        '</div>'
        '<div class="description">'
        f'{panels_selected:,} panels installed or modeled<br>'
        f'{source_available_kw:.1f} kW available source capacity<br>'
        f'{useful_capacity_kw:.1f} kW useful heating capacity<br>'
        f'{operating_hours:,} equivalent full-load hours<br><br>'
        'Actual annual output depends on load timing, '
        'thermal replenishment, and heat-pump operation.'
        '</div>'
        '</div>'
    )


# ============================================================
# 07 — SENSITIVITY ANALYSIS
# ============================================================

section(
    "07 / How sensitive are the results?",
    "Compare panel requirements and useful heating capacity "
    "at different source extraction rates.",
)

rows = []

for scenario_flux in [100, 125, 150]:

    scenario = calculate_system(
        target_kw=target_kw,
        wall_m2=wall_m2,
        panel_area=panel_area,
        flux=scenario_flux,
        derating=derating,
        packing=packing,
        cop=cop,
        mode=mode,
        existing_panels=existing_panels,
    )

    rows.append(
        {
            "Extraction (W/m²)": scenario_flux,
            "Panels needed": scenario["panels_needed"],
            "Panels modeled": scenario["panels_selected"],
            "Useful heating (kW)": round(
                scenario["useful_capacity_kw"],
                2,
            ),
            "Target capacity (%)": round(
                scenario["target_coverage_pct"],
                1,
            ),
        }
    )

sensitivity_df = pd.DataFrame(rows)

st.dataframe(
    sensitivity_df.style.format({
        "Extraction (W/m²)": "{:.0f}",
        "Panels needed": "{:.0f}",
        "Panels modeled": "{:.0f}",
        "Useful heating (kW)": "{:.2f}",
        "Target capacity (%)": "{:.1f}",
    }).set_properties(
        **{
            "background-color": "#FFFFFF",
            "color": "#18364C",
            "border-color": "#E0E8EF",
        }
    ),
    use_container_width=True,
    hide_index=True,
)

st.caption(
    "These are illustrative sensitivity scenarios, "
    "not measured performance. In existing-installation "
    "mode, the entered panel count stays fixed."
)


# ============================================================
# METHODS AND LIMITATIONS
# ============================================================

with st.expander(
    "Calculation methods, assumptions, references and limitations",
    expanded=False,
):

    st.markdown(
        """
### Calculation methods

**1. Source heat per panel**

`Panel heat (kW) = panel area × heat flux × (1 − derating) / 1000`

**2. Heat pump source fraction**

`Source fraction = 1 − 1/COP`

**3. Ground heat needed for selected heat pump**

`Required source heat = heat-pump capacity × source fraction`

**4. Panels needed**

`Panels required = ceil(required source heat / heat per panel)`

**5. Panel capacity**

`Available source heat = installed panels × heat per panel`

**6. Useful heat-pump capacity**

`Useful heating = min(heat-pump rating, available source heat / source fraction)`

**7. Illustrative annual output**

`Annual useful heat = min(building demand, useful heating × full-load hours)`

**8. Heat-pump electricity**

`Heat-pump electricity = useful heat / COP`

**9. Electricity avoided**

`Avoided electricity = useful heat − total electrical input`

---

### Why building demand and heat-pump capacity are separate

A geothermal heat pump may provide only part of the
heating or domestic hot-water demand of a building.

The model therefore treats:

- Total building annual heating demand
- Optional whole-building peak heating load
- Geothermal heat-pump rated capacity

as different quantities.

The full-building peak-load consistency check is only
performed if the whole-building peak is provided.

### Model limitations

The calculator does not simulate:

- Hourly heating loads
- Temperature changes in underground concrete or soil
- Thermal depletion and replenishment
- Groundwater effects
- Fluid temperature lift
- Actual heat-pump performance curves
- Hydraulic pressure losses
- Construction costs
- Maintenance expenses
- Equipment degradation
- Financial payback

Annual energy estimates are screening upper bounds.

Heat-pump COP is assumed constant.

Thermal derating and wall packing factors are
illustrative assumptions, not validated Enerdrape
engineering design factors.

If an existing installation contains more panels than
the minimum needed, its excess thermal source capacity
does not automatically increase useful heating beyond
the rated heat-pump capacity.

### References

**Enerdrape (2026).** *Geothermal panel technical datasheet.*
Characteristic heat extraction of 150 W/m² and panel
dimensions of 1.40 × 0.70 m.

**Self, S. J., Reddy, B. V., & Rosen, M. A. (2013).**
Geothermal heat pump systems: Status review and
comparison with other heating options.
*Applied Energy, 101*, 341–348.

https://doi.org/10.1016/j.apenergy.2012.01.048

**University of Illinois Abbott Enerdrape Study (2024).**
Experimental assessment of thermal extraction.
Its idealized component COP is not a whole-system COP.

---

**Disclaimer:** Independent educational prototype.
Not affiliated with Enerdrape. Results are not suitable
for final equipment selection or engineering design.
"""
    )


# ============================================================
# CSV EXPORT
# ============================================================

section(
    "Export your scenario",
    "Download the inputs and results for further analysis.",
)

export_df = pd.DataFrame(
    [
        {
            "mode": mode,
            "building_annual_demand_mwh": demand_mwh,
            "building_peak_kw_optional": building_peak_kw,
            "geothermal_heat_pump_rating_kw": target_kw,
            "available_wall_area_m2": wall_m2,
            "assumed_full_load_hours": operating_hours,
            "panel_area_m2": panel_area,
            "heat_extraction_w_m2": flux,
            "derating_percent": derating,
            "wall_packing_percent": packing,
            "heating_cop": cop,
            "auxiliary_w_per_panel": auxiliary_w,
            "panels_needed": panels_needed,
            "panels_that_fit": panels_fitting,
            "panels_selected": panels_selected,
            "panel_face_area_m2": installed_area_m2,
            "source_capacity_available_kw": source_available_kw,
            "source_capacity_utilized_kw": source_used_kw,
            "useful_heating_capacity_kw": useful_capacity_kw,
            "heat_pump_rating_achievable_percent": target_coverage_pct,
            "annual_useful_heat_upper_bound_mwh": annual_useful_mwh,
            "annual_building_coverage_upper_bound_percent": annual_coverage_pct,
            "heat_pump_electric_mwh": hp_electric_mwh,
            "auxiliary_electric_mwh": aux_electric_mwh,
            "total_electric_mwh": total_electric_mwh,
            "avoided_electric_mwh": avoided_electric_mwh,
            "electricity_cost_difference_usd": cost_difference_usd,
            "heater_comparison": comparison,
            "heater_rating_kw": heater_rating_kw,
            "heater_equivalents": heater_equivalents,
            "layout_exceeds_assumed_area": layout_exceeds_area,
        }
    ]
)

st.download_button(
    "Download scenario results (CSV)",
    data=export_df.to_csv(index=False).encode("utf-8"),
    file_name="underground_heat_feasibility.csv",
    mime="text/csv",
)

html(
    '<div class="footer-note">'
    'Independent educational prototype · '
    'Preliminary screening only · '
    'Annual production and financial comparisons are '
    'illustrative, not verified project forecasts.'
    '</div>'
)

import streamlit as st

st.set_page_config(
    page_title="Basic Engineering Calculator",
    page_icon="📐",
    layout="centered",
)

GRAVITY = 9.81

st.title("Basic Engineering Calculator")
st.caption("Fundamental engineering calculations and SI unit conversions")

st.info(
    "Educational tool only. Check the units, assumptions and results independently. "
    "Do not use this calculator as the sole basis for real engineering design decisions."
)

mode = st.radio(
    "Choose a tool",
    ["Engineering calculations", "SI unit conversions"],
    horizontal=True,
)

def number_input(label, key, help_text=None):
    return st.number_input(label, value=0.0, key=key, help=help_text)

if mode == "Engineering calculations":
    calculation = st.selectbox(
        "Select a calculation",
        [
            "Force",
            "Weight",
            "Work",
            "Average velocity",
            "Acceleration",
            "Power",
            "Pressure",
            "Density",
            "Momentum",
            "Kinetic energy",
        ],
    )

    st.subheader(calculation)

    if calculation == "Force":
        st.latex(r"F = m a")
        mass = number_input("Mass (kg)", "force_mass")
        acceleration = number_input("Acceleration (m/s²)", "force_acc")
        if st.button("Calculate force", type="primary"):
            st.success(f"Force = {mass * acceleration:,.6g} N")

    elif calculation == "Weight":
        st.latex(r"W = m g")
        mass = number_input("Mass (kg)", "weight_mass")
        if st.button("Calculate weight", type="primary"):
            st.success(f"Weight = {mass * GRAVITY:,.6g} N")
            st.caption(f"Using gravitational acceleration g = {GRAVITY} m/s².")

    elif calculation == "Work":
        st.latex(r"W = F d")
        force = number_input("Force (N)", "work_force")
        distance = number_input("Displacement (m)", "work_distance")
        if st.button("Calculate work", type="primary"):
            st.success(f"Work = {force * distance:,.6g} J")
            st.caption("Assumption: force and displacement act in the same direction.")

    elif calculation == "Average velocity":
        st.latex(r"v = \frac{d}{t}")
        distance = number_input("Distance (m)", "velocity_distance")
        time = number_input("Time (s)", "velocity_time", "Must be greater than zero.")
        if st.button("Calculate average velocity", type="primary"):
            if time == 0:
                st.error("Time must be greater than zero.")
            else:
                st.success(f"Average velocity = {distance / time:,.6g} m/s")

    elif calculation == "Acceleration":
        st.latex(r"a = \frac{v-u}{t}")
        initial = number_input("Initial velocity, u (m/s)", "acc_initial")
        final = number_input("Final velocity, v (m/s)", "acc_final")
        time = number_input("Time (s)", "acc_time", "Must be greater than zero.")
        if st.button("Calculate acceleration", type="primary"):
            if time == 0:
                st.error("Time must be greater than zero.")
            else:
                st.success(f"Acceleration = {(final - initial) / time:,.6g} m/s²")

    elif calculation == "Power":
        st.latex(r"P = \frac{W}{t}")
        work = number_input("Work done (J)", "power_work")
        time = number_input("Time (s)", "power_time", "Must be greater than zero.")
        if st.button("Calculate power", type="primary"):
            if time == 0:
                st.error("Time must be greater than zero.")
            else:
                st.success(f"Power = {work / time:,.6g} W")

    elif calculation == "Pressure":
        st.latex(r"p = \frac{F}{A}")
        force = number_input("Force (N)", "pressure_force")
        area = number_input("Area (m²)", "pressure_area", "Must be greater than zero.")
        if st.button("Calculate pressure", type="primary"):
            if area == 0:
                st.error("Area must be greater than zero.")
            else:
                st.success(f"Pressure = {force / area:,.6g} Pa")

    elif calculation == "Density":
        st.latex(r"\rho = \frac{m}{V}")
        mass = number_input("Mass (kg)", "density_mass")
        volume = number_input("Volume (m³)", "density_volume", "Must be greater than zero.")
        if st.button("Calculate density", type="primary"):
            if volume == 0:
                st.error("Volume must be greater than zero.")
            else:
                st.success(f"Density = {mass / volume:,.6g} kg/m³")

    elif calculation == "Momentum":
        st.latex(r"p = m v")
        mass = number_input("Mass (kg)", "momentum_mass")
        velocity = number_input("Velocity (m/s)", "momentum_velocity")
        if st.button("Calculate momentum", type="primary"):
            st.success(f"Momentum = {mass * velocity:,.6g} kg·m/s")

    elif calculation == "Kinetic energy":
        st.latex(r"KE = \frac{1}{2} m v^2")
        mass = number_input("Mass (kg)", "ke_mass")
        velocity = number_input("Velocity (m/s)", "ke_velocity")
        if st.button("Calculate kinetic energy", type="primary"):
            st.success(f"Kinetic energy = {0.5 * mass * velocity**2:,.6g} J")

else:
    conversion_data = {
        "Length": {"mm": 0.001, "cm": 0.01, "m": 1.0, "km": 1000.0},
        "Mass": {"mg": 0.000001, "g": 0.001, "kg": 1.0, "t": 1000.0},
        "Time": {"s": 1.0, "min": 60.0, "h": 3600.0},
        "Force": {"N": 1.0, "kN": 1000.0},
        "Pressure": {"Pa": 1.0, "kPa": 1000.0, "MPa": 1000000.0},
        "Energy": {"J": 1.0, "kJ": 1000.0},
        "Speed": {"m/s": 1.0, "km/h": 1 / 3.6},
        "Area": {"mm²": 0.000001, "cm²": 0.0001, "m²": 1.0},
        "Volume": {"cm³": 0.000001, "L": 0.001, "m³": 1.0},
    }

    category = st.selectbox("Select a quantity", list(conversion_data.keys()))
    units = conversion_data[category]
    col1, col2 = st.columns(2)
    with col1:
        value = st.number_input("Value", value=1.0, key="conversion_value")
        from_unit = st.selectbox("From unit", list(units.keys()), key="from_unit")
    with col2:
        st.write("")
        st.write("")
        to_unit = st.selectbox("To unit", list(units.keys()), key="to_unit")

    if st.button("Convert", type="primary"):
        converted = value * units[from_unit] / units[to_unit]
        st.success(f"{value:,.6g} {from_unit} = {converted:,.6g} {to_unit}")

st.divider()
st.caption("Created as an educational Python project. Verify calculations before practical use.")

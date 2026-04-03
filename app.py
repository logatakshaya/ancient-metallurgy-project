
import streamlit as st

# Page settings
st.set_page_config(page_title="Ancient Metallurgy", layout="wide")

# Sidebar
section = st.sidebar.selectbox(
    "Choose a Section",
    [
        "Home",
        "History",
        "Scientific Analysis",
        "Case Studies",
        "Types of Metals",
        "Extraction Methods",
        "Tools and Weapons",
        "Indian Metallurgy",
        "Gallery"
    ]
)

# Home
if section == "Home":
    st.title("Ancient Metallurgy")
    st.subheader("Material Analysis of Ancient Civilizations")

    st.header("Welcome")
    st.write(
        "Ancient metallurgy refers to the extraction and use of metals by early civilizations. "
        "It helped in making tools, weapons, buildings, and ornaments."
    )

   

    st.write("---")
    st.write("Project by")
    st.write("KISHORE . K")
    st.write("KIRUTHIKA . M")
    st.write("LOGATAKSHAYA . J")
    st.write("LOKITHA . M")

# History
elif section == "History":
    st.header("History of Ancient Metallurgy")
    st.write(
        "Early humans first used natural metals like gold and copper. "
        "Later, they learned how to make bronze and iron."
    )

    st.write("Major periods:")
    st.write("- Stone Age")
    st.write("- Copper Age")
    st.write("- Bronze Age")
    st.write("- Iron Age")

# Scientific Analysis
elif section == "Scientific Analysis":
    st.header("Scientific Analysis")
    st.write(
        "Metallurgical analysis studies metal composition, corrosion resistance, "
        "alloy formation, and physical structure."
    )

    st.write("Methods used:")
    st.write("- Chemical analysis")
    st.write("- Microscopic analysis")
    st.write("- X-ray analysis")
    st.write("- Corrosion studies")

# Case Studies
elif section == "Case Studies":
    st.header("Case Studies")

    st.subheader("Delhi Iron Pillar")
    st.write(
        "The Delhi Iron Pillar is famous because it has not rusted significantly for many centuries."
    )
    

    st.subheader("Tutankhamun's Dagger")
    st.write(
        "Tutankhamun's dagger was made from meteoric iron."
    )


# Types of Metals
elif section == "Types of Metals":
    st.header("Types of Ancient Metals")

    st.subheader("Gold")
    st.write("Used for jewellery and rituals.")

    st.subheader("Copper")
    st.write("One of the first metals used by humans.")
    

    st.subheader("Bronze")
    st.write("A strong alloy made from copper and tin.")

    st.subheader("Iron")
    st.write("Used for weapons, farming, and tools.")

# Extraction Methods
elif section == "Extraction Methods":
    st.header("Extraction Methods")

    st.write(
        "Ancient people extracted metals from ores using furnaces and charcoal."
    )

    st.write("Steps:")
    st.write("1. Mining")
    st.write("2. Crushing ores")
    st.write("3. Heating")
    st.write("4. Smelting")
    st.write("5. Shaping")



# Tools and Weapons
elif section == "Tools and Weapons":
    st.header("Tools and Weapons")

    st.write("Ancient tools and weapons included:")
    st.write("- Swords")
    st.write("- Shields")
    st.write("- Axes")
    st.write("- Spears")
    st.write("- Farming tools")

   

# Indian Metallurgy
elif section == "Indian Metallurgy":
    st.header("Indian Metallurgy Achievements")

    st.subheader("Wootz Steel")
    st.write("Ancient India produced high-quality Wootz steel.")
    

    st.subheader("Chola Bronze")
    st.write("The Chola dynasty created bronze statues using casting methods.")
    

    st.subheader("Harappan Copper")
    st.write("The Harappan civilization used copper for tools and ornaments.")
    


import streamlit as st
import asyncio
import dazl
import nest_asyncio

# !!! CRITICAL: This allows dazl to run inside Streamlit's loop !!!
nest_asyncio.apply()

st.title("Canton Dazl Explorer")

party_id = st.text_input("Party ID", "Alice::1220...")
url = "http://localhost:6865" # gRPC port

# Define the async function
async def fetch_data():
    async with dazl.connect(url=url, act_as=party_id) as client:
        # Fetch Active Contracts (Current Balance)
        acs = await client.active_contracts()
        return acs

if st.button("Run Query"):
    with st.spinner("Connecting to Ledger..."):
        try:
            # Run the async function using the patched loop
            results = asyncio.run(fetch_data())
            
            # Display
            st.write(f"Found {len(results)} active contracts")
            for contract in results:
                st.json(contract.cdata)
                
        except Exception as e:
            st.error(f"Dazl Error: {e}")

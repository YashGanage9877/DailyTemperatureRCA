"""
Maps engineering signal names to actual CAN column names.
Update these values after inspecting the processed CAN dataset.
"""

SIGNALS = {

    # -----------------------------
    # Identification
    # -----------------------------
    "timestamp": "timestamp",
    "vehicle_id": None,            

    # -----------------------------
    # Thermal
    # -----------------------------
    "battery_temp": "A_Max_Cell_Temp",
    "max_cell_temp": "A_Max_Cell_Temp",
    "min_cell_temp": "A_Min_Cell_Temp",

    "coolant_inlet_temp": "A_Coolant_Inlet_Temp",
    "coolant_outlet_temp": "A_Coolant_Outlet_Temp",

    # -----------------------------
    # Electrical
    # -----------------------------
    "pack_current": "A_Pack_Current_Value",
    "pack_voltage": "A_Pack_Voltage_Value",
    "soc": "A_SOC_Value",

    # -----------------------------
    # Cooling
    # -----------------------------
    "compressor_status": "ATC_Compressor_Enable",
    "compressor_speed": "BCS_Compressor_Speed",

    "pump_status": "Pump_Speed",

    # -----------------------------
    # Vehicle
    # -----------------------------
    "vehicle_speed": "WheelBasedVehicleSpeed_Rx",
    "vehicle_state": "DNR",

    # -----------------------------
    # Environment
    # -----------------------------
    "ambient_temp": "Ambient_Temprature",
}
import os

DATASETS = {

    "ev_charging": {
        "name": "EV Charging Stations",
        "table": "public.ev_charging_stations",
        "dataset_type": "geographic",

        "columns": [
          "station_name",
          "street_address",
          "intersection_directions",
          "city",
          "state",
          "zip",
          "latitude",
          "longitude",
          "geom",
          "fuel_type_code",
          "status_code",
          "access_days_time",
          "restricted_access",
          "access_code",
          "access_detail_code",
          "station_phone",
          "ev_connector_types",
          "ev_level1_evse_num",
          "ev_level2_evse_num",
          "ev_dc_fast_count",
          "ev_other_info",
          "ev_network",
          "ev_pricing",
          "ev_j1772_connector_count",
          "ev_j1772_power_output_kw",
          "ev_ccs_connector_count",
          "ev_ccs_power_output_kw",
          "ev_chademo_connector_count",
          "ev_chademo_power_output_kw",
          "ev_j3400_connector_count",
          "ev_j3400_power_output_kw"
      ],

"default_columns": [
    "station_name",
    "street_address",
    "city",
    "state",
    "zip",
    "geom"
],

        "schema": """
TABLE: public.ev_charging_stations

Purpose:
Contains electric vehicle charging station information.

Available columns:

LOCATION:
- station_name: TEXT
- street_address: TEXT
- intersection_directions: TEXT
- city: TEXT
- state: TEXT
- zip: TEXT
- latitude: TEXT
- longitude: TEXT
- geom: geometry(Point, 4326)

STATION INFORMATION:
- fuel_type_code: TEXT
- status_code: TEXT
- access_days_time: TEXT
- restricted_access: TEXT
- access_code: TEXT
- access_detail_code: TEXT
- station_phone: TEXT

EV INFORMATION:
- ev_connector_types: TEXT
- ev_level1_evse_num: TEXT
- ev_level2_evse_num: TEXT
- ev_dc_fast_count: TEXT
- ev_other_info: TEXT
- ev_network: TEXT
- ev_pricing: TEXT

POWER INFORMATION:
- ev_j1772_connector_count: TEXT
- ev_j1772_power_output_kw: TEXT
- ev_ccs_connector_count: TEXT
- ev_ccs_power_output_kw: TEXT
- ev_chademo_connector_count: TEXT
- ev_chademo_power_output_kw: TEXT
- ev_j3400_connector_count: TEXT
- ev_j3400_power_output_kw: TEXT

Use only these listed columns.
"""
    },

    "alternative_fuels": {
        "name": "Alternative Fuel Stations",
        "table": "public.alternative_fuel_stations",
        "dataset_type": "geographic",

        "columns": [
    "station_name",
    "street_address",
    "intersection_directions",
    "city",
    "state",
    "zip",
    "latitude",
    "longitude",
    "geom",
    "fuel_type_code",
    "status_code",
    "access_days_time",
    "restricted_access",
    "access_code",
    "access_detail_code",
    "station_phone",
    "facility_type",
    "hydrogen_is_retail",
    "hydrogen_pressures",
    "hydrogen_standards",
    "hydrogen_status_link",
    "ng_fill_type_code",
    "ng_psi",
    "ng_vehicle_class",
    "cng_dispenser_num",
    "cng_fill_type_code",
    "cng_psi",
    "lng_vehicle_class",
    "bd_blends",
    "rd_blends",
    "rd_blended_with_biodiesel",
    "rd_maximum_biodiesel_level",
    "lpg_primary",
    "lpg_nozzle_types",
    "e85_blender_pump",
    "e85_other_ethanol_blends",
    "ev_connector_types",
    "ev_level1_evse_num",
    "ev_level2_evse_num",
    "ev_dc_fast_count",
    "ev_network",
    "ev_pricing"
],

"default_columns": [
    "station_name",
    "street_address",
    "city",
    "state",
    "zip",
    "fuel_type_code",
    "geom"
],

        "schema": """
TABLE: public.alternative_fuel_stations

Purpose:
Contains alternative fuel station information, including
hydrogen, biodiesel, renewable diesel, CNG, LNG, propane,
E85 and electric vehicle stations.

Available columns:

LOCATION:
- station_name: TEXT
- street_address: TEXT
- intersection_directions: TEXT
- city: TEXT
- state: TEXT
- zip: TEXT
- latitude: DOUBLE PRECISION
- longitude: DOUBLE PRECISION
- geom: geometry(Point, 4326)

STATION INFORMATION:
- fuel_type_code: TEXT
- status_code: TEXT
- access_days_time: TEXT
- restricted_access: TEXT
- access_code: TEXT
- access_detail_code: TEXT
- station_phone: TEXT
- facility_type: TEXT

HYDROGEN INFORMATION:
- hydrogen_is_retail: TEXT
- hydrogen_pressures: TEXT
- hydrogen_standards: TEXT
- hydrogen_status_link: TEXT

NATURAL GAS INFORMATION:
- ng_fill_type_code: TEXT
- ng_psi: TEXT
- ng_vehicle_class: TEXT
- cng_dispenser_num: TEXT
- cng_fill_type_code: TEXT
- cng_psi: TEXT
- lng_vehicle_class: TEXT

BIODIESEL AND RENEWABLE DIESEL:
- bd_blends: TEXT
- rd_blends: TEXT
- rd_blended_with_biodiesel: TEXT
- rd_maximum_biodiesel_level: TEXT

PROPANE AND ETHANOL:
- lpg_primary: TEXT
- lpg_nozzle_types: TEXT
- e85_blender_pump: TEXT
- e85_other_ethanol_blends: TEXT

EV INFORMATION:
- ev_connector_types: TEXT
- ev_level1_evse_num: TEXT
- ev_level2_evse_num: TEXT
- ev_dc_fast_count: TEXT
- ev_network: TEXT
- ev_pricing: TEXT

Use only these listed columns.
"""
    },

    "vehicle_registrations": {
    "name": "Ontario Vehicle Registrations",
    "table": "public.ontario_vehicle_registrations",
    "dataset_type": "statistical",

    "columns": [
        "ref_date",
        "geo",
        "vehicle_type",
        "fuel_type",
        "value"
    ],

    "default_columns": [
        "ref_date",
        "fuel_type",
        "value"
    ],

    "schema": """
TABLE: public.ontario_vehicle_registrations

Purpose:
Contains annual Ontario road motor vehicle registration
statistics grouped by vehicle type and fuel type.

Available columns (all columns are nullable):

- ref_date: INTEGER, nullable
- geo: TEXT, nullable
- vehicle_type: TEXT, nullable
- fuel_type: TEXT, nullable
- value: BIGINT, nullable

NULL HANDLING RULES:

- Any column may contain NULL values.
- NULL means the information is missing or unavailable.
- Never assume NULL means zero.
- Do not exclude NULL records unless the user requests it.
- Use IS NULL or IS NOT NULL to filter missing values.
- Use COALESCE only when the user explicitly requests
  a replacement for missing values.
- COUNT(value) excludes NULL values.
- COUNT(*) counts all matching records, including records
  with NULL values.
- SUM(value) ignores NULL values.
- Do not invent missing registration counts.
"""
}
}


DATABASES = {
    "canada_geo": {
        "name": "Canada Geospatial Database",

        "connection": {
            "host": os.getenv("DB_HOST"),
            "port": os.getenv("DB_PORT", "5432"),
            "database": os.getenv("DB_NAME"),
            "user": os.getenv("DB_USER"),
            "password": os.getenv("DB_PASSWORD")
        }
    }
}


def get_database(database_id):
    if database_id not in DATABASES:
        raise ValueError(
            f"Unknown database configuration: {database_id}"
        )

    return DATABASES[database_id]
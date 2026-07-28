class ReportPrinter:

    @staticmethod
    def print(report):

        features = report["features"]
        rca = report["rca"]

        print("\n")
        print("=" * 70)
        print("BATTERY OVERHEATING RCA REPORT")
        print("=" * 70)

        print(f"Vehicle              : {report['vehicle']}")
        print(f"Event ID             : {report['event_id']}")
        print(f"Generated            : {report['generated_at']}")

        print("\nEVENT")

        print(f"Start Time           : {report['start_time']}")
        print(f"End Time             : {report['end_time']}")

        print("\nTHERMAL")

        print(f"Maximum Temp         : {features['MaxBatteryTemp']:.2f} °C")
        print(f"Average Temp         : {features['AverageBatteryTemp']:.2f} °C")
        print(f"Temperature Range    : {features['TemperatureRange']:.2f} °C")

        print("\nELECTRICAL")

        print(f"Peak Current         : {features['PeakCurrent']:.2f} A")
        print(f"Peak Power           : {features['PeakPowerKW']:.2f} kW")

        print("\nCOOLING")

        print(f"Average ΔT           : {features['AverageCoolantDelta']:.2f} °C")
        print(f"Idle Percentage      : {features['IdlePercentage']:.2f} %")

        print("\nROOT CAUSE")

        print(f"Root Cause           : {rca['Root_Cause']}")
        print(f"Severity             : {rca['Severity']}")
        print(f"Confidence           : {rca['Confidence']} %")

        print("\nEvidence")

        for item in rca["Evidence"]:
            print(f"  ✓ {item}")

        print("=" * 70)
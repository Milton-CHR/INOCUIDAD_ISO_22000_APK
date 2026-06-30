import requests


SUPABASE_URL = (
    "https://lzeigxhrgqoalemasadj.supabase.co"
)

SUPABASE_KEY = (
    "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imx6ZWlneGhyZ3FvYWxlbWFzYWRqIiwicm9sZSI6ImFub24iLCJpYXQiOjE3Nzk4OTU0MDksImV4cCI6MjA5NTQ3MTQwOX0.WT5W1jXPSMo6Rm2LbZ1kI2H5_PM2WAFB7TdDFaqmVkI"
)


class SupabaseService:


    @staticmethod
    def send_report(data):

        url = (
            f"{SUPABASE_URL}/rest/v1/reportes"
        )

        headers = {

            "apikey": SUPABASE_KEY,

            "Authorization":
                f"Bearer {SUPABASE_KEY}",

            "Content-Type":
                "application/json",

            "Prefer":
                "return=minimal"
        }


        response = requests.post(

            url,

            json=data,

            headers=headers
        )


        return response
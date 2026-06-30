from services.supabase_service import (
    SupabaseService
)


class ReportController:


    @staticmethod
    def save_report(data):

        response = (
            SupabaseService.send_report(data)
        )

        if response.status_code in [200, 201]:

            return True

        return False
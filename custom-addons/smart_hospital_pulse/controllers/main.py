import json

from odoo import http
from odoo.http import request


class HospitalVitalsController(http.Controller):

    @http.route(
        '/api/hospital/vitals/update',
        type='http',          # raw HTTP so an IoT device can POST a flat JSON body
        auth='public',        # no Odoo login needed (external device)
        csrf=False,           # disable CSRF for machine-to-machine calls
        methods=['POST'],
    )
    def update_vitals(self, **kwargs):
        # 1) Parse the incoming JSON payload: {"ticket_id": 3, "heart_rate": 155}
        try:
            payload = json.loads(request.httprequest.data or b'{}')
        except (ValueError, TypeError):
            return request.make_json_response(
                {'status': 'error', 'message': 'Invalid JSON body'}, status=400)

        ticket_id = payload.get('ticket_id')
        heart_rate = payload.get('heart_rate')
        if not ticket_id or heart_rate is None:
            return request.make_json_response(
                {'status': 'error', 'message': 'ticket_id and heart_rate are required'},
                status=400)

        # 2) Securely locate the ticket (sudo: public user cannot write crm.lead).
        lead = request.env['crm.lead'].sudo().browse(int(ticket_id))
        if not lead.exists():
            return request.make_json_response(
                {'status': 'error', 'message': 'Ticket %s not found' % ticket_id},
                status=404)

        # 3) Update the vital -> this fires the write() override (auto-escalation).
        lead.write({'patient_heart_rate': int(heart_rate)})

        # 4) Return a clean 200 OK JSON response.
        return request.make_json_response({
            'status': 'ok',
            'ticket_id': lead.id,
            'patient_heart_rate': lead.patient_heart_rate,
            'is_critical_iot_alert': lead.is_critical_iot_alert,
            'priority': lead.priority,
        })

from odoo import models, fields


class CrmLead(models.Model):
    # Inherit the existing Triage Ticket model (from Task 3 CRM repurposing)
    _inherit = 'crm.lead'

    # --- Custom IoT fields ---
    patient_heart_rate = fields.Integer(
        string='Patient Heart Rate (BPM)',
    )
    is_critical_iot_alert = fields.Boolean(
        string='Critical IoT Alert',
        default=False,
    )

    def write(self, vals):
        # 1) Preserve Odoo's native save behaviour FIRST (clean super() usage).
        res = super(CrmLead, self).write(vals)

        # 2) React only when an IoT reading is part of this write.
        if 'patient_heart_rate' in vals:
            for lead in self:
                hr = lead.patient_heart_rate
                if hr and (hr < 40 or hr > 140):
                    # Remember if this is a fresh escalation (avoid chatter spam).
                    newly_critical = not lead.is_critical_iot_alert
                    # Escalate via super() so we DON'T re-trigger this override.
                    super(CrmLead, lead).write({
                        'priority': '3',                # 3 stars (highest urgency)
                        'is_critical_iot_alert': True,
                    })
                    if newly_critical:
                        lead.message_post(
                            body="SYSTEM OVERRIDE: CRITICAL VITALS DETECTED."
                        )
                elif lead.is_critical_iot_alert:
                    # Vitals normalised -> clear the visual alert flag.
                    super(CrmLead, lead).write({'is_critical_iot_alert': False})

        return res

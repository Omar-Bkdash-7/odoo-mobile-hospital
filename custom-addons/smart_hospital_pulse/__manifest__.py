{
    'name': 'Smart Hospital Pulse',
    'version': '19.0.1.0',
    'summary': 'Simulated IoT vitals + automated triage escalation',
    'description': """
Project Pulse — listens to external IoT heart-rate monitors via a public
HTTP API, overrides crm.lead.write() to auto-escalate critical patients,
and posts a CRITICAL VITALS alert into the ticket chatter.
""",
    'category': 'Sales/CRM',
    'author': 'Smart Mobile Hospital Team',
    'depends': ['crm'],
    'data': [
        'views/crm_triage_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}

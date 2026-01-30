import re
from typing import Dict, List

class HousingSupportKnowledgeBase:
    """Housing Support knowledge base with common staff questions and HIPAA-compliant procedures"""
    
    def __init__(self):
        self.knowledge_base = self._initialize_knowledge_base()
    
    def _initialize_knowledge_base(self) -> Dict[str, str]:
        """Initialize the Housing Support knowledge base with common staff procedures"""
        return {
            # Server and VPN Access
            "server_login": """
Server and VPN Access:
1. Use your staff credentials to log into the server or VPN portal
2. If locked out, contact your supervisor for reset
3. Never share your login credentials with others
4. Always log out when finished, especially when working with sensitive data
5. Report any system errors to IT support immediately
Remember: System access requires appropriate permissions and training.
            """,
            
            "client_documentation": """
HIPAA-Compliant Client Documentation:
1. Access client records only through authorized systems
2. Document all client interactions in the designated fields
3. Use client identifiers only when necessary for care coordination
4. Never save client information on personal devices or unsecured drives
5. Follow the "minimum necessary" principle for data access
6. Report any privacy breaches to your compliance officer immediately
7. Complete annual HIPAA training as required
Always prioritize client privacy and dignity in all documentation.
            """,
            
            # Referral and Resource Management
            "referral_process": """
Client Referral Procedures:
1. Assess client needs using standardized assessment tools
2. Check eligibility requirements for specific programs
3. Complete referral forms with accurate, complete information
4. Submit referrals through the secure referral system
5. Document referral status and follow-up requirements
6. Coordinate with partner agencies through secure channels
7. Update client records with referral outcomes
Remember: Referrals should always serve the client's best interests.
            """,
            
            "emergency_protocols": """
Emergency Response Documentation:
1. Activate emergency procedures according to severity level
2. Document incident details immediately in the emergency log
3. Notify appropriate supervisors and emergency services
4. Complete incident reports within required timeframe
5. Follow up with clients affected by the emergency
6. Review and update emergency response plans quarterly
7. Maintain confidentiality while ensuring safety
Client safety is always the top priority.
            """,
            
            # Grant and Compliance
            "grant_reporting": """
Grant Reporting Requirements:
1. Track required metrics using the standardized reporting tools
2. Maintain accurate service delivery records
3. Generate monthly reports through the grant management system
4. Review reports for accuracy before submission
5. Submit reports by established deadlines
6. Maintain supporting documentation for audit purposes
7. Attend grant compliance training sessions
Accurate reporting ensures continued funding for housing services.
            """,
            
            "compliance_audits": """
Compliance and Audit Preparation:
1. Maintain current documentation for all client services
2. Ensure all staff have completed required trainings
3. Review files for completeness and accuracy quarterly
4. Prepare audit documentation packages in advance
5. Conduct internal compliance reviews regularly
6. Address any compliance issues immediately
7. Document all corrective actions taken
Compliance protects our clients and ensures quality service.
            """,
            
            # Scheduling and Coordination
            "client_scheduling": """
Client Appointment Scheduling:
1. Use the secure scheduling system for all client appointments
2. Confirm appointment details with clients through approved channels
3. Document all scheduling changes in client records
4. Coordinate with other service providers to avoid conflicts
5. Send reminders through approved communication methods
6. Maintain confidentiality in all scheduling communications
7. Update availability status in real-time
Efficient scheduling ensures clients receive timely services.
            """,
            
            "resource_coordination": """
Resource Coordination Procedures:
1. Maintain current inventory of available housing resources
2. Update resource database regularly with availability status
3. Coordinate with partner agencies through secure communication
4. Document all resource allocations and referrals
5. Follow up on resource utilization outcomes
6. Report resource gaps to program supervisors
7. Participate in resource coordination meetings
Effective resource coordination maximizes housing placement success.
            """,
            
            # Data Management
            "data_entry": """
Secure Data Entry Practices:
1. Enter data only into authorized, secure systems
2. Double-check all entries for accuracy
3. Save work frequently to prevent data loss
4. Use secure connections when accessing client data
5. Never copy client data to external applications
6. Report system errors or unusual activity immediately
7. Complete data entry within required timeframes
Accurate data entry is essential for quality client care.
            """,
            
            "system_troubleshooting": """
Common System Issues and Solutions:
1. Slow system performance: Clear cache, restart browser, check internet
2. Login issues: Verify credentials, check caps lock, contact supervisor
3. Data not saving: Check internet connection, try different browser
4. System errors: Document error messages, report to IT support
5. Printing issues: Check printer connection, try different printer
6. Mobile access: Use approved mobile apps only, secure connection
7. Password issues: Follow secure password reset procedures
Always report persistent issues to maintain system security.
            """,
            
            # Staff Support
            "training_resources": """
Staff Training and Development:
1. Complete mandatory HIPAA and compliance training annually
2. **Security Training Requirements:**
   - Monthly security trainings are MANDATORY for all staff
   - Access trainings through the KnowBe4 website: https://training.knowbe4.com
   - Complete 2 maximum security trainings per month as scheduled by the organization
   - Failure to complete mandatory security trainings may affect system access
3. **KnowBe4 Login Issues:**
   - If you experience problems logging into the KnowBe4 platform, contact the IT Manager directly
   - Do NOT contact the IT help desk or training coordinator for KnowBe4 access issues
   - For password reset: Use the "Forgot Password" option on the KnowBe4 login page
   - Follow the password reset instructions sent to your email
4. Attend housing best practices workshops quarterly
5. Utilize online training modules for system updates
6. Participate in peer learning and case consultations
7. Request additional training for new systems or procedures
8. Share knowledge with team members through proper channels
9. Maintain training records in staff development files
Ongoing training improves service quality and compliance. Security awareness protects our organization and clients.
            """,
            
            "supervisor_support": """
When to Contact Supervisors:
1. Complex client cases requiring additional expertise
2. System access issues beyond standard procedures
3. Potential compliance or privacy concerns
4. Emergency situations requiring immediate attention
5. Resource allocation decisions beyond your authority
6. Inter-agency coordination challenges
7. Staffing or workload concerns affecting service quality
Supervisors are there to support you in providing excellent client care.
            """,
            
            # IT Support Information
            "it_support": """
IT Support Hours and Contact Information:

EXTERNAL IT SUPPORT - Exigent Technologies (MSP):
- Business Hours: Monday through Friday, 8:30 AM - 5:30 PM
- Submissions outside business hours will be reviewed on the next business day
- After-hours support: Call 973-770-0500 x3 for urgent issues outside business hours

INTERNAL IT SUPPORT:
- Contact: Email apligrim@stclaresservices.org
- Business Hours: Monday through Friday, 8:00 AM - 4:30 PM
- Submissions outside business hours will be reviewed on the next business day

WHO HANDLES WHAT:

INTERNAL IT MANAGER HANDLES:
User & Access Management:
- Creating and deleting user accounts
- Password resets and account unlocks
- Granting/revoking access to systems, folders, and applications
- New employee setup and terminated employee removal
- Managing distribution lists and email groups

First-Level User Support:
- Basic "how-to" questions about company software
- Helping users with email signatures, forwarding, out-of-office
- Printer setup on individual workstations
- Basic troubleshooting (restart, reconnect, simple fixes)
- Software installation requests (approved software only)

Internal Processes & Policies:
- IT policy questions and enforcement
- Software license management and procurement
- Hardware requests and approval (laptops, monitors, peripherals)
- IT budget and purchasing decisions
- Vendor relationship management
- IT documentation and internal knowledge base
- Coordinating with MSP on behalf of users

Business Applications & Projects:
- Managing internal business applications
- Coordinating software rollouts and updates
- Training users on company systems
- IT project planning and management
- Reporting and analytics on IT metrics

EXTERNAL MSP (EXIGENT) HANDLES:
Infrastructure & Network:
- Server management, maintenance, and monitoring
- Network infrastructure (routers, switches, firewalls)
- Wi-Fi access points and network configuration
- VPN setup and troubleshooting
- Network performance and security
- Backup systems and disaster recovery

Advanced Technical Support:
- Complex hardware failures requiring diagnosis
- Operating system issues and rebuilds
- Advanced email server problems (Exchange, O365 backend)
- Database issues and maintenance
- Application errors requiring technical expertise
- Security patches and system updates

Security & Compliance:
- Firewall management and security rules
- Antivirus/anti-malware enterprise management
- Security monitoring and threat response
- Data backup and recovery execution
- Compliance monitoring (HIPAA, PCI-DSS, etc.)
- Security incident response

Cloud & Hosted Services:
- Cloud infrastructure management (Azure, AWS, etc.)
- Office 365/Microsoft 365 administration (backend)
- Cloud backup and storage management
- SaaS application integration and support

Hardware Repairs & Maintenance:
- Server hardware repairs and upgrades
- Network equipment repairs and replacement
- Complex workstation hardware issues
- Data center management
- Equipment lifecycle management

GENERAL GUIDELINES:
- For basic user issues, account access, and internal software questions: Contact Internal IT Manager
- For network problems, server issues, and advanced technical problems: Contact Exigent Technologies
- For urgent after-hours infrastructure issues: Call Exigent Technologies support line
- When in doubt, start with Internal IT Manager who can coordinate with Exigent if needed
- **IMPORTANT**: Exigent Technologies (MSP) can handle ALL IT issues but may require longer wait times
- **FASTER RESOLUTION**: The Internal IT Manager may be able to resolve many issues more quickly
- **Escalation**: Internal IT Manager can escalate complex issues to Exigent when necessary
            """
        }
    
    def get_relevant_context(self, query: str) -> str:
        """Get relevant knowledge base content based on the query"""
        query_lower = query.lower()
        
        # Keywords for different categories
        keywords = {
            "it_support": ["it", "exigent", "technology", "after hours", "business hours", "apligrim", "msp", "password", "account", "user", "access", "printer", "software", "hardware", "network", "server", "vpn", "infrastructure", "security", "backup", "cloud", "o365", "office 365", "email", "troubleshooting", "installation", "procurement", "budget", "vendor", "project", "training", "monitoring", "maintenance", "firewall", "antivirus", "compliance", "disaster recovery", "database", "router", "switch", "wifi", "laptop", "monitor", "peripheral"],
            "server": ["server", "vpn", "login", "access", "portal", "connection", "remote"],
            "client": ["client", "documentation", "record", "hipaa", "privacy", "confidential"],
            "referral": ["referral", "resource", "coordination", "partner", "agency"],
            "emergency": ["emergency", "crisis", "incident", "urgent", "safety"],
            "grant": ["grant", "reporting", "compliance", "audit", "funding", "metrics"],
            "scheduling": ["schedule", "appointment", "booking", "calendar", "timing"],
            "data": ["data", "entry", "input", "system", "database", "records"],
            "troubleshooting": ["troubleshoot", "error", "issue", "problem", "fix", "help"],
            "training": ["training", "development", "learning", "education", "skills", "security", "knowbe4", "mandatory", "password", "reset", "forgot"],
            "supervisor": ["supervisor", "manager", "lead", "escalate"]
        }
        
        # Find matching knowledge base entries
        relevant_content = []
        
        for category, keyword_list in keywords.items():
            if any(keyword in query_lower for keyword in keyword_list):
                # Find the matching knowledge base entry
                for key, content in self.knowledge_base.items():
                    if category == key or (category == 'it' and key == 'it_support'):  # Handle it_support special case
                        relevant_content.append(content)
                        break
        
        # If no specific matches found, return general help info
        if not relevant_content:
            relevant_content.append(self.knowledge_base.get("supervisor_support", ""))
        
        return "\n\n".join(relevant_content[:3])  # Limit to top 3 relevant sections
    
    def add_knowledge(self, category: str, content: str):
        """Add new knowledge to the knowledge base"""
        self.knowledge_base[category] = content
    
    def search_knowledge(self, query: str) -> List[str]:
        """Search knowledge base for matching entries"""
        query_lower = query.lower()
        matches = []
        
        for key, content in self.knowledge_base.items():
            if query_lower in key.lower() or query_lower in content.lower():
                matches.append(f"{key}:\n{content}")
        
        return matches

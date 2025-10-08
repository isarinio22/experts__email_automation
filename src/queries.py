"""
SQL Queries for the Experts Council project.
This module contains all SQL queries and related constants.
"""

def get_product_group_case_statement():
    """Returns the CASE statement for product group categorization"""
    return """
        CASE
            WHEN (TOPIC) ILIKE '%password management and cpm (pam self-hosted)%'
              OR (TOPIC) ILIKE '%pvwa & user interface (pam self-hosted)%'
              OR (TOPIC) ILIKE '%discovery & accounts feed (pam self-hosted)%'
              OR (TOPIC) ILIKE '%privileged session manager (pam self-hosted)%'
              OR (TOPIC) ILIKE '%auth & ldap int (pam self-hosted)%'
              OR (TOPIC) ILIKE '%privileged threat analytics (pta)%'
              OR (TOPIC) ILIKE '%pam%'
              OR (TOPIC) ILIKE '%plugins (pam self-hosted)%'
              OR (TOPIC) ILIKE '%discovery & audit (dna)%'
              OR (TOPIC) ILIKE '%vault/infra (pam self-hosted)%'
              OR (TOPIC) ILIKE '%privileged session manager for ssh (pam self-hosted)%'
            THEN 'PAM Self-Hosted'

            WHEN (TOPIC) ILIKE '%endpoint privilege manager (epm)%'
              OR (TOPIC) ILIKE '%endpoint privilege manager saas%'
              OR (TOPIC) ILIKE '%epm agent%'
              OR (TOPIC) ILIKE '%epm console%'
              OR TOPIC ILIKE '%EPM for Windows%'
              OR TOPIC ILIKE '%EPM for Linux%'
              OR TOPIC ILIKE '%EPM For Mac%'
              OR TOPIC ILIKE '%Identity Bridge%'
              OR TOPIC ILIKE '%Endpoint Sign-In%'
            THEN 'EPM'

            WHEN ((TOPIC) ILIKE '%identity%'
              OR (TOPIC) ILIKE '%multi-factor authentication%'
              OR (TOPIC) ILIKE '%single sign-on%'
              OR (TOPIC) ILIKE '%lifecycle management%'
              OR (TOPIC) ILIKE '%directory services%'
              OR (TOPIC) ILIKE '%user behavior analytics%'
              OR (TOPIC) ILIKE '%endpoint & mobile security%'
              OR (TOPIC) ILIKE '%cloud operations%'
              OR (TOPIC) ILIKE '%developer tools and apis%')
              AND TOPIC NOT ILIKE '%Identity Bridge%'
            THEN 'Identity'

            WHEN (TOPIC) ILIKE '%secrets manager%'
              OR (TOPIC) ILIKE '%cp, ccp, ascp%'
              OR (TOPIC) ILIKE '%conjur enterprise on-premises%'
              OR (TOPIC) ILIKE '%conjur oss%'
              OR (TOPIC) ILIKE '%synchronizer%'
              OR (TOPIC) ILIKE '%conjur integrations%'
              OR (TOPIC) ILIKE '%isv, rpa%'
              OR (TOPIC) ILIKE '%pvwa & user interface for cp (secrets manager)%'
              OR (TOPIC) ILIKE '%conjur cloud (saas)%'
              OR (TOPIC) ILIKE '%secrets hub%'
            THEN 'Secrets Manager'

            WHEN (TOPIC) ILIKE '%privilege cloud%'
              OR (TOPIC) ILIKE '%pvwa & user interface (privilege cloud)%'
              OR (TOPIC) ILIKE '%password management and cpm (privilege cloud)%'
              OR (TOPIC) ILIKE '%discovery & accounts feed (privilege cloud)%'
              OR (TOPIC) ILIKE '%privileged session manager (privilege cloud)%'
              OR (TOPIC) ILIKE '%privileged session manager for ssh (privilege cloud)%'
              OR TOPIC ILIKE '%Secrets Rotation (Privilege Cloud)%'
              OR TOPIC ILIKE '%Discovery (Privilege Cloud)%'
            THEN 'Privilege Cloud'

            WHEN (TOPIC) ILIKE '%cloud security%'
              OR (TOPIC) ILIKE '%secure cloud access (sca)%'
              OR (TOPIC) ILIKE '%secure cloud access%'
              OR (TOPIC) ILIKE '%sca%'
            THEN 'Secure Cloud Access (SCA)'

            WHEN (TOPIC) ILIKE '%remote access%'
              OR (TOPIC) ILIKE '%remote access connector%'
              OR (TOPIC) ILIKE '%remote access saas%'
              OR (TOPIC) ILIKE '%remote access mobile%'
            THEN 'Remote Access'

            WHEN (TOPIC) ILIKE '%secure web sessions%'
              OR (TOPIC) ILIKE '%secure web sessions (sws)%'
              OR (TOPIC) ILIKE '%sws%'
            THEN 'Secure Web Sessions'

            WHEN (TOPIC) ILIKE '%secure infrastructure access (sia)%'
              OR (TOPIC) ILIKE '%secure infrastructure access%'
              OR (TOPIC) ILIKE '%sia%'
              OR (TOPIC) ILIKE '%rdp%'
              OR (TOPIC) ILIKE '%ssh%'
              OR (TOPIC) ILIKE '%kubernetes%'
              OR (TOPIC) ILIKE '%database%'
            THEN 'Secure Infrastructure Access (SIA)'

            WHEN (TOPIC) ILIKE '%machine identity security (venafi)%'
              OR (TOPIC) ILIKE '%machine identity security%'
              OR (TOPIC) ILIKE '%venafi%'
              OR (TOPIC) ILIKE '%certificate manager for kubernetes%'
              OR (TOPIC) ILIKE '%certificate manager, saas (formerly tls protect cloud)%'
              OR (TOPIC) ILIKE '%certificate manager, self-hosted (formerly tls protect)%'
              OR (TOPIC) ILIKE '%code sign manager (formerly code signing)%'
              OR (TOPIC) ILIKE '%ssh manager for machines (formerly ssh protect)%'
              OR (TOPIC) ILIKE '%workload identity manager (formerly firefly)%'
              OR (TOPIC) ILIKE '%zero touch pki%'
            THEN 'Machine Identity Security (Venafi)'

            WHEN TOPIC ILIKE '%Risk Management%'
              OR TOPIC ILIKE '%Risk Management (RM)%'
            THEN 'Risk Management'

            WHEN TOPIC ILIKE '%Threat Detection & Response%'
              OR TOPIC ILIKE '%TDR%'
            THEN 'Threat Detection & Response'

            WHEN (TOPIC) ILIKE '%cyberark secure browser%'
              OR (TOPIC) ILIKE '%csb%'
            THEN 'CyberArk Secure Browser'

            WHEN (TOPIC) ILIKE '%managed service provider%'
              OR (TOPIC) ILIKE '%msp%'
            THEN 'Managed Service Provider'

            WHEN (TOPIC) ILIKE '%security bulletin%'
            THEN 'Security Bulletin'

            WHEN (TOPIC) ILIKE '%maintenance bulletin%'
            THEN 'Maintenance Bulletin'

            WHEN (TOPIC) ILIKE '%marketplace%'
            THEN 'Marketplace'

            WHEN (TOPIC) ILIKE '%telemetry%'
            THEN 'Telemetry'

            WHEN (TOPIC) ILIKE '%cyberark community feedback%'
            THEN 'CyberArk Community Feedback'

            ELSE 'Other'
        END AS PRODUCT_GROUP
    """

def get_new_questions_query():
    """Returns SQL query for new unanswered questions (last 7 days)"""
    return f"""
    SELECT DISTINCT FEED_ITEM_ID,
    FEED_ITEM_TITLE,
        {get_product_group_case_statement()},
        'https://community.cyberark.com/s/question/' || FEED_ITEM_ID AS LINK
        FROM MAIN_DB.MAIN.TC_FEED_T
        WHERE FEED_ITEM_BEST_COMMENT_ID IS NULL
        AND  FEED_ITEM_CREATED_DATE >= CURRENT_DATE - INTERVAL '7 DAY'
        AND  FEED_ITEM_TYPE = 'QuestionPost';
    """

def get_old_questions_query():
    """Returns SQL query for old unanswered questions (older than 30 days)"""
    return f"""
    SELECT DISTINCT FEED_ITEM_ID,
    FEED_ITEM_TITLE,
        {get_product_group_case_statement()},
        'https://community.cyberark.com/s/question/' || FEED_ITEM_ID AS LINK
        FROM MAIN_DB.MAIN.TC_FEED_T
        WHERE FEED_ITEM_BEST_COMMENT_ID IS NULL
        AND FEED_ITEM_CREATED_DATE < CURRENT_DATE - INTERVAL '30 DAY'
        AND  FEED_ITEM_TYPE = 'QuestionPost'
        LIMIT 100;
    """

import ast
import pandas as pd
from extractor import extract_data_as_dataframe
from queries import get_new_questions_query, get_old_questions_query

def get_new_unanswered_questions() -> pd.DataFrame:
    """Get unanswered questions from the last 7 days categorized by product group."""
    try:
        df = extract_data_as_dataframe(get_new_questions_query())
        print(f"Successfully retrieved {len(df)} new unanswered questions")
        return df
    except Exception as e:
        print(f"Error executing query: {e}")
        return pd.DataFrame()

def get_old_unanswered_questions() -> pd.DataFrame:
    """Get unanswered questions older than 30 days categorized by product group."""
    try:
        df = extract_data_as_dataframe(get_old_questions_query())
        print(f"Successfully retrieved {len(df)} old unanswered questions")
        return df
    except Exception as e:
        print(f"Error executing query: {e}")
        return pd.DataFrame()

def build_links_dict(df: pd.DataFrame) -> dict:
    """Build dictionary with PRODUCT_GROUP as key and list of [LINK, FEED_ITEM_TITLE] as values."""
    return df.groupby('PRODUCT_GROUP')[['LINK', 'FEED_ITEM_TITLE']].apply(lambda g: g.values.tolist()).to_dict()

def load_experts_data(csv_path: str = r'C:\dev\Projects\Experts_Council\data\experts_data.csv') -> pd.DataFrame:
    """Load experts data from CSV file."""
    return pd.read_csv(csv_path)

def generate_email(first_name: str, new_links: list, old_links: list) -> str:
    """Generate personalized email content for an expert."""
    # Build plain text for new questions (5 words of title, dash, link)
    if new_links:
        new_links_txt = ''
        for link, title in new_links:
            title_words = title.split()[:5]
            short_title = ' '.join(title_words) + ('...' if len(title_words) == 5 else '')
            new_links_txt += f'- {short_title} - {link}\n'
    else:
        new_links_txt = 'No new questions that need a response.\n'
    
    # Build plain text for old questions (5 words of title, dash, link)
    if old_links:
        old_links_txt = ''
        for link, title in old_links:
            title_words = title.split()[:5]
            short_title = ' '.join(title_words) + ('...' if len(title_words) == 5 else '')
            old_links_txt += f'- {short_title} - {link}\n'
    else:
        old_links_txt = 'No older questions without a response.\n'
    
    return f'''Hi {first_name},

Here's your weekly digest of community opportunities for the Expert's Council. These updates are tailored to the topics you've identified as areas of expertise. See the links below to dive directly into the conversations.

💬 New Questions that need a Response
These are new questions that need a response. We aim to provide customers with a response within 5 hours of posting.

{new_links_txt}
🚨 Older Questions without a Response
These questions are over a month old and critically need a response:

{old_links_txt}
Thank you for your help this week! Reach out to Sofia or Juli if you have any questions.'''

def generate_personal_emails() -> dict:
    """Generate personalized emails for all experts."""
    # Get data
    new_df = get_new_unanswered_questions()
    old_df = get_old_unanswered_questions()
    
    # Build dictionaries
    new_links_dict = build_links_dict(new_df)
    old_links_dict = build_links_dict(old_df)
    
    # Load experts data
    experts_data = load_experts_data()
    
    # Generate emails
    personal_emails = {}
    for _, row in experts_data.iterrows():
        email = row['email']
        name = row['name']
        first_name = name.split()[0] if isinstance(name, str) and name else ''
        topics = row['topics_list']
        
        # Parse topics list
        if isinstance(topics, str):
            try:
                topics = ast.literal_eval(topics)
            except Exception:
                topics = [topics]
        
        # Collect relevant questions
        new_links = []
        old_links = []
        for topic in topics:
            if topic in new_links_dict:
                new_links.extend(new_links_dict[topic])
            if topic in old_links_dict:
                old_links.extend(old_links_dict[topic])
        
        # Generate email
        email_body = generate_email(first_name, new_links, old_links)
        personal_emails[email] = email_body
    
    return personal_emails

def export_emails_to_csv(personal_emails: dict, output_path: str = None) -> str:
    """
    Export personalized emails to CSV file.
    
    Args:
        personal_emails: Dictionary with email addresses as keys and email content as values
        output_path: Path for the output CSV file. If None, uses default path with timestamp
    
    Returns:
        str: Path to the created CSV file
    """
    from datetime import datetime
    import os
    
    if output_path is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"C:\\dev\\Projects\\Experts_Council\\data\\experts_emails_{timestamp}.csv"
    
    # Create DataFrame from emails dictionary
    emails_data = []
    for email_address, email_content in personal_emails.items():
        emails_data.append({
            'email_address': email_address,
            'subject': 'Weekly Expert\'s Council Community Digest',
            'email_content': email_content,
            'content_length': len(email_content),
            'generated_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
    
    emails_df = pd.DataFrame(emails_data)
    
    # Export to CSV
    emails_df.to_csv(output_path, index=False, encoding='utf-8')
    
    print(f"✅ Exported {len(personal_emails)} emails to: {output_path}")
    return output_path

def main():
    """Main pipeline execution."""
    personal_emails = generate_personal_emails()
    
    # Print first email as example
    if personal_emails:
        first_email = list(personal_emails.keys())[0]
        print("Sample email:")
        print("=" * 50)
        print(personal_emails[first_email])
        print("=" * 50)
        print(f"Generated {len(personal_emails)} personalized emails")
        
        # Export to CSV
        csv_path = export_emails_to_csv(personal_emails)
        print(f"📁 CSV file saved at: {csv_path}")

if __name__ == "__main__":
    main()

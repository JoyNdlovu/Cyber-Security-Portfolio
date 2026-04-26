#Practical Task

# Email Simulator Program

# --- OOP Email Simulator --- #

# --- Email Class --- #

class Email():
# A class for creating email objects.
    def __init__(self, email_address, Subject_line, email_content):
        """ A constructor for setting up the email details."""
        # Instance variables for each email.
        self.email_address = email_address
        self.Subject_line = Subject_line
        self.email_content = email_content
        self.has_been_read = False

    # A Mark_as_read() method to change the 'has_been_read'
    def mark_as_read(self):
        """ A function for marking an email as read."""
        # Instance variable for a specific object from False to True.
        self.has_been_read = True

# --- Lists --- #
# An empty list outside the class to store the email objects.
inbox = []

# --- Functions --- #
def populate_inbox():
    """ A function for creating sample emails and add them to the inbox."""

    email_1 = Email(
        "Welcome@HyperionDev.com",
        "Welcome to HyperionDev.",
        "Thank you for joining HyperionDev, We are thrilled to have you."
                   )
    
    email_2 = Email(
        "bootcamp@hyperiondev.com",
        "Excellent work in the bootcamp!",
        "You are doing an excellent job. Keep pushing hard and stay focused."
                   )
    
    email_3 = Email(
        "results@hyperiondev.com",
        "Excellent Marks!",
        "Congratulations on your great perfomance in the bootcamp."
                   )
    
    # Adding the emails to the Inbox list
    inbox.append(email_1)
    inbox.append(email_2)
    inbox.append(email_3)

def list_emails():
    """A function for listing all email subject lines with index numbers."""
    if len(inbox) == 0:
        print("\nYour inbox is empty.\n")
    else:
        print("\nInbox: ")

        # Displaying a subject line with its index
        for index, email in enumerate(inbox):
            print(f"{index}: {email.Subject_line}")
            print()

def read_email(index):
    """ A function for displaying a selected email and marking it as read."""
    # Check if index is valid
    if 0 <= index < len(inbox):
        email = inbox[index]

        # Displaying the email details
        print("\nEmail Details: ")
        print(f"From: {email.email_address}")
        print(f"Subject: {email.Subject_line}")
        print(f"Content: {email.email_content}\n")
        
        # Marking an email as read
        email.mark_as_read()
        print(f"Email from {email.email_address} marked as read.\n")
    else:
        print("\nInvalid Email Index.\n")

def view_unread_emails():
    """ A function for displaying an unread email subject lines only. """
    unread_found = False
    print("\nUnread Emails: ")
    for index, email in enumerate(inbox):
        if email.has_been_read is False:
            print(f"{index} {email.Subject_line}")
            unread_found = True

    if unread_found is False:
        print("There are no unread emails.")
    print()

# --- Email Program --- #

# Call the function to populate the inbox for further use in your program.
populate_inbox()

# Display the menu options for each iteration of the loop.
while True:
    try:
        user_choice = int(
            input(
                """\nWould you like to:
    1. Read an email
    2. View unread emails
    3. Quit application

    Enter selection: """
            )
        )

        if user_choice == 1:
            # A list of all emails before asking which one to read
            list_emails()

            try:
                index = int(input("Enter the index of the email you would like to read: "))
                read_email(index)
            except ValueError:
                print("\nPlease enter a valid number for the email index.\n")

        elif user_choice == 2:
            # Displaying only unread emails
            view_unread_emails()

        elif user_choice == 3:
            # Ending the program
            print("\nGoodbye!\n")
            break

        else:
            print("Oops -incorrect input.")

    except ValueError:
        print("\nOops - Enter a number from the Menu.\n")
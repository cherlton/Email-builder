import sib_api_v3_sdk
from sib_api_v3_sdk.rest import ApiException
from config import BREVO_API_KEY, BREVO_LIST_ID  # ✅ Add this!

configuration = sib_api_v3_sdk.Configuration()
configuration.api_key['api-key'] = BREVO_API_KEY

api_instance = sib_api_v3_sdk.ContactsApi(sib_api_v3_sdk.ApiClient(configuration))
def add_donor_to_brevo(email, first_name, last_name, birthday, interests):
    """
    Add or update donor in Brevo list with custom attributes.
    """
    contact = sib_api_v3_sdk.CreateContact(
        email=email,
        attributes={
            'FIRSTNAME': first_name,
            'LASTNAME': last_name,
            'BIRTHDAY': birthday,  # Format: YYYY-MM-DD
            'INTERESTS': interests  # ✅ Send as a list!
        },
        list_ids=[int(BREVO_LIST_ID)],
        update_enabled=True  # Update if exists
    )
    print('contants',contact)
    print('Brevo Contacts:',contact.to_dict())


    try:
        api_response = api_instance.create_contact(contact)
        return api_response
    except ApiException as e:
        print("Exception when calling Brevo API: %s\n" % e)
        raise

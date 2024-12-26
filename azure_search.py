import os
from azure.search.documents.indexes import SearchIndexClient
from azure.core.credentials import AzureKeyCredential
from dotenv import load_dotenv
from azure.search.documents import SearchClient

class AzureSearchHub:
    """
    Provides operations for managing Azure Cognitive Search indexes, 
    including schema retrieval, index duplication, and document handling.
    """

    def __init__(self):
        """
        Initializes an instance of the AzureSearchHub class, loading configuration
        values from environment variables.
        """
        load_dotenv()
        self.search_service: str = os.getenv("NAME_SEARCH_SERVICES")
        self.admin_key: str = os.getenv("ADMIN_KEY")
        self.index_name: str = os.getenv("INDEX_NAME")
        self.new_name_index: str = os.getenv("NEW_NAME_INDEX")

    def create_client(self) -> SearchClient:
        """
        Creates and returns a SearchClient instance for interacting with the Azure Cognitive Search service.

        :return: An instance of SearchClient configured with the service endpoint and credentials.
        :rtype: SearchClient
        """
        client = SearchClient(
            endpoint=f"https://{self.search_service}.search.windows.net",
            credential=AzureKeyCredential(self.admin_key),
        )
        return client
    
    def create_client_index(self) -> SearchIndexClient:
        """
        Creates and returns a SearchClient instance for interacting with the Azure Cognitive Search service.

        :return: An instance of SearchClient configured with the service endpoint and credentials.
        :rtype: SearchClientIndex
        """
        client = SearchIndexClient(
            endpoint=f"https://{self.search_service}.search.windows.net",
            credential=AzureKeyCredential(self.admin_key),
        )
        return client

    def get_index_schema(self):
        """
        Retrieves the schema of the existing Azure Cognitive Search index.

        :return: The definition of the specified search index.
        :rtype: Index
        """
        client = self.create_client_index()
        index_definition = client.get_index(self.index_name)
        return index_definition

    def duplicate_index(self):
        """
        Creates a duplicate of the existing Azure Cognitive Search index, assigning a new name.
        """
        index_definition = self.get_index_schema()
        index_definition.name = self.new_name_index
        client = self.create_client_index()
        client.create_index(index_definition)

    def retrieve_vector_documents(self):
        """
        Retrieves all vector documents from the existing Azure Cognitive Search index.

        :return: A result containing all documents retrieved from the index.
        :rtype: SearchResults
        """
        client = self.create_client()
        result = client.search(search_text="*")
        return result

    def load_documents_to_new_index(self):
        """
        Transfers documents from the existing index to the newly created duplicate index.
        """
        client = self.create_client()
        documents = self.retrieve_vector_documents()
        client =self.create_client()
        client.upload_documents()
        
       

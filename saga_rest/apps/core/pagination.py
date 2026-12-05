"""pagination module."""

from rest_framework.pagination import PageNumberPagination

class StandardPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = "page_size"
    max_page_size = 1000

"""
page_size Default cuando el cliente no espesifica la cantidad de datos a mostrar
page_size_query_param es lo que se envia en la url para espicificar la cantidad de  datos a mostrar Ejem: ?page_size=10
max_page_size Maximo admitido por la api al mismo tiempo
"""

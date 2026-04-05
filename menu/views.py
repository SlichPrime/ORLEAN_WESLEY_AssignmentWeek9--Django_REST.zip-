from pymongo import MongoClient
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

client = MongoClient("mongodb://localhost:27017/")
db = client["quickbite_db"]
collection = db["menu"]


# GET ALL MENU
@api_view(['GET'])
def get_menu(request):
    try:
        data = list(collection.find({}, {"_id": 0}))
        return Response(data, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# CREATE MENU
@api_view(['POST'])
def create_menu(request):
    try:
        data = request.data
        
        # simple validation
        if "name" not in data or "price" not in data:
            return Response({"error": "name and price required"}, status=400)

        collection.insert_one(data)
        return Response({"message": "created"}, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({"error": str(e)}, status=500)


# UPDATE MENU
@api_view(['PUT'])
def update_menu(request, name):
    try:
        data = request.data
        result = collection.update_one({"name": name}, {"$set": data})

        if result.matched_count == 0:
            return Response({"error": "not found"}, status=404)

        return Response({"message": "updated"}, status=200)
    except Exception as e:
        return Response({"error": str(e)}, status=500)


# DELETE MENU
@api_view(['DELETE'])
def delete_menu(request, name):
    try:
        result = collection.delete_one({"name": name})

        if result.deleted_count == 0:
            return Response({"error": "not found"}, status=404)

        return Response({"message": "deleted"}, status=200)
    except Exception as e:
        return Response({"error": str(e)}, status=500)
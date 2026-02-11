from django.shortcuts import render
from django.http import HttpResponse

from shop.models import Products, Contacts, Orders, Orderupdates
from math import ceil
import json

from django.views.decorators.csrf import csrf_exempt  # for payment
from paytm import Checksum
MERCHANT_KEY = 'kbzk1DSbJiV_O3p5'

# Create your views here.

def index(request):
    # products = (Products.objects.all())
    # n= len(products)
    # nSlides = n//4+ ceil((n/4)-(n//4))
    # allprods = [[products, range(1,nSlides), nSlides],
    #             [products, range(1,nSlides), nSlides]]
    # params = {'allprods':allprods}

    allprods = []
    catprods = Products.objects.values('category', 'id')

    cats = {item['category'] for item in catprods}

    for cat in cats:
        prod = Products.objects.filter(category=cat)

        n = len(prod)
        nSlides = n//4 + ceil((n/4)-(n//4))
        allprods.append([prod, range(1, nSlides), nSlides])
    params = {'allprods': allprods}
    return render(request, 'shop/index.html', params)


def searchMatch(query, item):
    # return true if matches
    if query in item.desc.lower() or query in item.product_name.lower() or query in item.category.lower():
        return True
    else:
        return False


def search(request):

    query = request.GET.get('search')

    allprods = []
    catprods = Products.objects.values('category', 'id')

    cats = {item['category'] for item in catprods}

    for cat in cats:
        prodtemp = Products.objects.filter(category=cat)
        prod = [item for item in prodtemp if searchMatch(query, item)]
        n = len(prod)
        nSlides = n//4 + ceil((n/4)-(n//4))

        if len(prod) != 0:
            allprods.append([prod, range(1, nSlides), nSlides])

    params = {'allprods': allprods, 'msg': ""}

    if len(allprods) == 0:
        params = {'msg': 'please enter relevant search parameters'}

    return render(request, 'shop/search.html', params)


def about(request):
    return render(request, 'shop/about.html')


def contact(request):
    contacted = False
    if request.method == "POST":
        firstname = request.POST.get("firstname", "")
        lastname = request.POST.get("lastname", "")
        email = request.POST.get("email", "")
        phone = request.POST.get("phone", "")
        desc = request.POST.get("floatingTextarea", "")

        contact = Contacts(firstname=firstname, lastname=lastname,
                           email=email, phone=phone, desc=desc)
        contact.save()

        contacted = True

    return render(request, 'shop/contact.html', {'contacted': contacted})


def tracker(request):
    if request.method == "POST":
        orderId = request.POST.get("orderId", "")
        email = request.POST.get("email", "")

        order = Orders.objects.filter(order_id=orderId, email=email)

        if len(order) > 0:
            update = Orderupdates.objects.filter(order_id=orderId)
            updates = []
            for item in update:
                updates.append(
                    {'text': item.update_desc, 'time': item.timestamp})
                response = json.dumps(
                    {'status': 'success', 'updates': updates, 'item_json': order[0].items_json}, default=str)
            return HttpResponse(response)

        else:
            return HttpResponse('{"status":"noitem"}')
        # except Exception as e:
        #     return HttpResponse('{}')

    return render(request, 'shop/tracker.html')


def productView(request, myid):
    prod = Products.objects.filter(id=myid)
    # fetch product using id
    params = {'product': prod[0]}
    return render(request, 'shop/prodview.html', params)


def checkout(request):
    if request.method == "POST":
        items_json = request.POST.get("itemsJson", "")
        amount = request.POST.get('amount', "")
        name = request.POST.get("name", "")
        email = request.POST.get("email", "")
        address = request.POST.get("address1", "") + \
            " " + request.POST.get("address2", "")
        city = request.POST.get("city", "")
        state = request.POST.get("state", "")
        zip = request.POST.get("zip_code", "")
        phone = request.POST.get("phone", "")

        order = Orders(items_json=items_json, name=name, email=email,
                       address=address, city=city, state=state, zip=zip, phone=phone, amount=amount)
        order.save()

        update = Orderupdates(order_id=order.order_id,
                              update_desc="The Order has been Placed")
        update.save()

        orderd = True

        id = order.order_id

        # return render(request, 'shop/checkout.html', {'orderd': orderd, 'id': id})

        # for payment
        # request paytm to transfer amount to account after payment by user
        money = str(amount)
        param_dict = {

            'MID': 'WorldP64425807474247',
            'ORDER_ID': str(order.order_id),
            'TXN_AMOUNT': '1',
            'CUST_ID': email,
            'INDUSTRY_TYPE_ID': 'Retail',
            'WEBSITE': 'WEBSTAGING',
            'CHANNEL_ID': 'WEB',
            'CALLBACK_URL': 'http://127.0.0.1:8000/shop/handlerequest/',

        }
        param_dict['CHECKSUMHASH'] = Checksum.generate_checksum(
            param_dict, MERCHANT_KEY)
        return render(request, 'shop/paytm.html', {'param_dict': param_dict})

    return render(request, 'shop/checkout.html')


@csrf_exempt
def handlerequest(request):
    # paytm will send you post request here

    form = request.POST    # request from paytm
    response_dict = {}

    for i in form.keys():
        response_dict[i] = form[i]
        if i == 'CHECKSUMHASH':
            checksum = form[i]

    verify = Checksum.verify_checksum(response_dict, MERCHANT_KEY, checksum)
    if verify:
        if response_dict['RESPCODE'] == '01':
            print('order successful')
        else:
            print('order was not successful because' +
                  response_dict['RESPMSG'])
    return render(request, 'shop/paymentstatus.html', {'response': response_dict})

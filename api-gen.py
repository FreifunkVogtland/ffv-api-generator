#!/usr/bin/python3
# -*- coding: utf-8; -*-
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2018-2020, Sven Eckelmann <sven@narfation.org>

import copy
import json
import os
import os.path
import sys

generic_api = {
    'api': '0.5.4',
    'name': 'Freifunk Vogtland',

    'contact': {
        'email': 'kontakt@freifunk-vogtland.net',
        'facebook': 'https://www.facebook.com/vogtland.freifunk.net',
        'ml': 'info@freifunk-vogtland.net',
        'twitter': '@FreifunkV',
        'irc': 'ircs://irc.hackint.org:6697/ffv',
        'webform': 'https://vogtland.freifunk.net/kontakt/',
        'mastodon': 'https://vogtland.social/@Freifunk',
    },
    'feeds': [
        {
            'category': 'blog',
            'name': 'Freifunk Vogtland Blog',
            'type': 'rss',
            'url': 'https://vogtland.freifunk.net/feed/',
        },
    ],
    'nodeMaps': [
        {
            'interval': '1min',
            'technicalType': 'nodelist',
            'url': 'https://mapdata.freifunk-vogtland.net/',
        },
    ],
    'state': {
        'focus': [
            'infrastructure/backbone',
            'Public Free Wifi',
            'Social Community Building',
            'Free internet access',
        ],
        'lastchange': '1970-01-01T01:00:00Z',
        'nodes': 0
    },
    'techDetails': {
        'firmware': {
                'docs': 'https://github.com/FreifunkVogtland/site-ffv',
                'name': 'Gluon',
                'url': 'https://firmware.freifunk-vogtland.net/',
                'vpnaccess': 'automatic',
        },
        'legals': [
            'vpnnational',
            'vpninternational',
        ],
        'networks': {
            'ipv4': [
                {
                    'network': '10.204.0.0/16',
                },
            ],
            'ipv6': [
                {
                    'network': '2a03:2260:200f::/48',
                },
            ],
        },
        'routing': [
            'batman-adv',
        ],
        'updatemode': [
            'autoupdate',
        ],
    },
    'timeline': [
        {
            'timestamp': '2016-04-12',
            'category': 'lifecycle',
            'description': 'Refounding of Freifunk Vogtland',
            'url': 'https://vogtland.freifunk.net/mailman3/hyperkitty/list/info@freifunk-vogtland.net/thread/QANI7KKWLHA7NESKCGDW5MAODU7W7HOS/',
        },
        {
            'timestamp': '2016-05-10',
            'category': 'technical',
            'description': 'Meeting with Freifunk Chemnitz, start to use their VPN server infrastructure',
            'url': 'https://vogtland.freifunk.net/mailman3/hyperkitty/list/info@freifunk-vogtland.net/thread/LEXIDQ66ZOXN2TSVQ3CKXYNZZA7ZLF5K/',
        },
        {
            'timestamp': '2016-05-15',
            'category': 'technical',
            'description': 'First Gluon based firmware b20160515-v',
            'url': 'https://github.com/FreifunkVogtland/site-ffv/tree/b20160515-v',
        },
        {
            'timestamp': '2016-06-08',
            'category': 'technical',
            'description': 'First Freifunk Vogtland VPN server vpn01',
            'url': 'https://github.com/FreifunkVogtland/site-ffv/commit/167dc5588025cdfc881cac46edbeddc1dddcb278',
        },
        {
            'timestamp': '2016-10-04',
            'category': 'technical',
            'description': 'FFRL based uplink, split from the Freifunk Chemnitz VPN server infrastructure',
            'url': 'https://vogtland.freifunk.net/mailman3/hyperkitty/list/info@freifunk-vogtland.net/thread/H6S6E6PRMKY6JTL35PZ6XFS6X4NXQQZ6/',
        },
        {
            'timestamp': '2016-10-25',
            'category': 'organization',
            'description': 'Founding of Freifunk Vogtland e.V.',
            'url': 'https://vogtland.freifunk.net/mailman3/hyperkitty/list/info@freifunk-vogtland.net/message/ZCFDPWATQFZQLMBW6HEXLT26KCPFQM2T/',
        },
        {
            'timestamp': '2018-07-08',
            'category': 'technical',
            'description': 'Firmware b20180708-exp splits Freifunk Vogtland in municipality based domains',
            'url': 'https://github.com/FreifunkVogtland/site-ffv/tree/b20180708-exp',
        },
        {
            'timestamp': '2019-12-31',
            'category': 'organization',
            'description': 'Closing of Freifunk Vogtland e.V.',
            'url': 'https://vogtland.freifunk.net/wer-ist-freifunk-vogtland/',
        },
    ],
    'url': 'https://vogtland.freifunk.net/',
}

cities = {
    "A": {
        'location': {
            'city': 'Adorf',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.316667,
                'lon': 12.266667,
            },
        },
    },
    "AE": {
        'location': {
            'city': 'Auerbach',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.509444,
                'lon': 12.4,
            },
        },
    },
    "BB": {
        'location': {
            'city': 'Bad Brambach',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.216667,
                'lon': 12.316667,
            },
        },
    },
    "BE": {
        'location': {
            'city': 'Bad Elster',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.281944,
                'lon': 12.234722,
            },
        },
    },
    "B": {
        'location': {
            'city': 'Bergen',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.476389,
                'lon': 12.279167,
            },
        },
    },
    "BOE": {
        'location': {
            'city': 'Bösenbrunn',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.397222,
                'lon': 12.1,
            },
        },
    },
    "EIC": {
        'location': {
            'city': 'Eichigt',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.35,
                'lon': 12.166667,
            },
        },
    },
    "ELL": {
        'location': {
            'city': 'Ellefeld',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.483333,
                'lon': 12.4,
            },
        },
    },
    "ELS": {
        'location': {
            'city': 'Elsterberg',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.6,
                'lon': 12.166667,
            },
        },
    },
    "FST": {
        'location': {
            'city': 'Falkenstein',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.466667,
                'lon': 12.366667,
            },
        },
    },
    "GB": {
        'location': {
            'city': 'Grünbach',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.452778,
                'lon': 12.362778,
            },
        },
    },
    "HDG": {
        'location': {
            'city': 'Heinsdorfergrund',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.622222,
                'lon': 12.372222,
            },
        },
    },
    "K": {
        'location': {
            'city': 'Klingenthal',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.357126,
                'lon': 12.468452,
            },
        },
    },
    "LE": {
        'location': {
            'city': 'Lengenfeld',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.569454,
                'lon': 12.364973,
            },
        },
    },
    "L": {
        'location': {
            'city': 'Limbach',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.583889,
                'lon': 12.252778,
            },
        },
    },
    "MKN": {
        'location': {
            'city': 'Markneukirchen',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.316667,
                'lon': 12.316667,
            },
        },
    },
    "MTL": {
        'location': {
            'city': 'Mühlental',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.451944,
                'lon': 12.481389,
            },
        },
    },
    "MH": {
        'location': {
            'city': 'Muldenhammer',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.435556,
                'lon': 12.462778,
            },
        },
    },
    "N": {
        'location': {
            'city': 'Netzschkau',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.616667,
                'lon': 12.25,
            },
        },
    },
    "NSZ": {
        'location': {
            'city': 'Neuensalz',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.518056,
                'lon': 12.220556,
            },
        },
    },
    "NMK": {
        'location': {
            'city': 'Neumark',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.666667,
                'lon': 12.35,
            },
        },
    },
    "NST": {
        'location': {
            'city': 'Neustadt',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.466667,
                'lon': 12.333333,
            },
        },
    },
    "OEL": {
        'location': {
            'city': 'Oelsnitz',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.416667,
                'lon': 12.166667,
            },
        },
    },
    "PMF": {
        'location': {
            'city': 'Pausa-Mühltroff',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.58225,
                'lon': 11.992194,
            },
        },
    },
    "PL": {
        'location': {
            'city': 'Plauen',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.483333,
                'lon': 12.116667,
            },
        },
    },
    "POE": {
        'location': {
            'city': 'Pöhl',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.566667,
                'lon': 12.15,
            },
        },
    },
    "RC": {
        'location': {
            'city': 'Reichenbach',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.620802,
                'lon': 12.303262,
            },
        },
    },
    "RDW": {
        'location': {
            'city': 'Rodewisch',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.516667,
                'lon': 12.416667,
            },
        },
    },
    "RBH": {
        'location': {
            'city': 'Rosenbach',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.54,
                'lon': 12.040556,
            },
        },
    },
    "S": {
        'location': {
            'city': 'Schöneck',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.366667,
                'lon': 12.316667,
            },
            'address': {
               'name': 'hateotu.de (bei GK)',
               'street': 'Waldstraße 7',
               'zipcode': '08261'
           },
        },
        'timeline': [
            {
                'timestamp': '2013-01-01',
                'category': 'lifecycle',
                'description': 'Founding of Freifunk Vogtland',
                'url': 'https://vogtland.freifunk.net/wer-ist-freifunk-vogtland/',
            },
            {
                'timestamp': '2016-04-12',
                'category': 'lifecycle',
                'description': 'Refounding of Freifunk Vogtland',
                'url': 'https://vogtland.freifunk.net/mailman3/hyperkitty/list/info@freifunk-vogtland.net/thread/QANI7KKWLHA7NESKCGDW5MAODU7W7HOS/',
            },
            {
                'timestamp': '2016-05-10',
                'category': 'technical',
                'description': 'Meeting with Freifunk Chemnitz, start to use their VPN server infrastructure',
                'url': 'https://vogtland.freifunk.net/mailman3/hyperkitty/list/info@freifunk-vogtland.net/thread/LEXIDQ66ZOXN2TSVQ3CKXYNZZA7ZLF5K/',
            },
            {
                'timestamp': '2016-05-15',
                'category': 'technical',
                'description': 'First Gluon based firmware b20160515-v',
                'url': 'https://github.com/FreifunkVogtland/site-ffv/tree/b20160515-v',
            },
            {
                'timestamp': '2016-06-08',
                'category': 'technical',
                'description': 'First Freifunk Vogtland VPN server vpn01',
                'url': 'https://github.com/FreifunkVogtland/site-ffv/commit/167dc5588025cdfc881cac46edbeddc1dddcb278',
            },
            {
                'timestamp': '2016-10-04',
                'category': 'technical',
                'description': 'FFRL based uplink, split from the Freifunk Chemnitz VPN server infrastructure',
                'url': 'https://vogtland.freifunk.net/mailman3/hyperkitty/list/info@freifunk-vogtland.net/thread/H6S6E6PRMKY6JTL35PZ6XFS6X4NXQQZ6/',
            },
            {
                'timestamp': '2016-10-25',
                'category': 'organization',
                'description': 'Founding of Freifunk Vogtland e.V.',
                'url': 'https://vogtland.freifunk.net/mailman3/hyperkitty/list/info@freifunk-vogtland.net/message/ZCFDPWATQFZQLMBW6HEXLT26KCPFQM2T/',
            },
            {
                'timestamp': '2018-07-08',
                'category': 'technical',
                'description': 'Firmware b20180708-exp splits Freifunk Vogtland in municipality based domains',
                'url': 'https://github.com/FreifunkVogtland/site-ffv/tree/b20180708-exp',
            },
            {
                'timestamp': '2019-12-31',
                'category': 'organization',
                'description': 'Closing of Freifunk Vogtland e.V.',
                'url': 'https://vogtland.freifunk.net/wer-ist-freifunk-vogtland/',
            },
        ],
    },
    "SBG": {
        'location': {
            'city': 'Steinberg',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.538889,
                'lon': 12.477778,
            },
        },
    },
    "T": {
        'location': {
            'city': 'Theuma',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.47,
                'lon': 12.2225,
            },
        },
    },
    "TDF": {
        'location': {
            'city': 'Tirpersdorf',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.434722,
                'lon': 12.254167,
            },
        },
    },
    "TR": {
        'location': {
            'city': 'Treuen',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.5425,
                'lon': 12.302222,
            },
        },
    },
    "TRI": {
        'location': {
            'city': 'Triebel',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.35,
                'lon': 12.133333,
            },
        },
    },
    "WEI": {
        'location': {
            'city': 'Weischlitz',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.447222,
                'lon': 12.059722,
            },
        },
    },
    "WER": {
        'location': {
            'city': 'Werda',
            'country': 'DE',
            'state': 'DE-SN',
            'geoCode': {
                'lat': 50.4375,
                'lon': 12.305556,
            },
        },
    },
}


def dump_json(data, filename):
    with open(filename, 'w') as f:
        json.dump(data, f)
        f.flush()
        os.fsync(f.fileno())


def filter_nodes_city(meshviewer, prefix):
    domain_code = 'ffv_' + prefix.lower()
    nodelist_city = {
        'nodes': [],
        'updated_at': meshviewer['timestamp'],
        'version': '1.0.1',
    }

    for node in meshviewer['nodes']:
        if 'domain' not in node:
            continue

        if node['domain'] != domain_code:
            continue

        if 'node_id' not in node:
            continue

        if 'hostname' not in node:
            continue

        if 'lastseen' not in node:
            continue

        if 'is_online' not in node:
            continue

        if 'clients' not in node:
            continue

        entry = {
            'name': node['hostname'],
            'id': node['node_id'],
            'status': {
                'lastcontact': node['lastseen'],
                'clients': node['clients'],
                'online': node['is_online'],
            },
        }

        if 'location' in node and 'latitude' in node['location'] and 'longitude' in node['location']:
            entry['position'] = {
                'lat': node['location']['latitude'],
                'long': node['location']['longitude'],
            }

        nodelist_city['nodes'].append(entry)

    return nodelist_city


def generate_city_data(nodelist, prefix):
    apidata = copy.deepcopy(generic_api)

    for replacekey in cities[prefix]:
        apidata[replacekey] = cities[prefix][replacekey]

    apidata['state']['lastchange'] = nodelist['updated_at']
    apidata['state']['nodes'] = len(nodelist['nodes'])
    apidata['nodeMaps'][0]['url'] += 'nodelist-%s.json' % (prefix)

    return apidata


def main():
    if len(sys.argv) != 3:
        print("./api-gen.py MESHVIEWERJSON OUTPATH")
        sys.exit(1)

    meshviewerjson = sys.argv[1]
    outpath = sys.argv[2]

    # load
    meshviewer = json.load(open(meshviewerjson))

    # store
    for prefix in cities:
        nodelist_city = filter_nodes_city(meshviewer, prefix)
        data = generate_city_data(nodelist_city, prefix)

        outfile = os.path.join(outpath, 'ffapi-%s.json' % (prefix))
        outfiletmp = os.path.join(outpath, 'ffapi-%s.json.tmp' % (prefix))

        outnodelist = os.path.join(outpath, 'nodelist-%s.json' % (prefix))
        outnodelisttmp = os.path.join(outpath, 'nodelist-%s.json.tmp' %
                                               (prefix))

        dump_json(data, outfiletmp)
        dump_json(nodelist_city, outnodelisttmp)

        os.rename(outfiletmp, outfile)
        os.rename(outnodelisttmp, outnodelist)


if __name__ == "__main__":
    main()

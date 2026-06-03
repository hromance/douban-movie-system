import request from './request'

export function getScore(){

    return request.get(
        '/statistics/score'
    )

}

export function getYear(){

    return request.get(
        '/statistics/year'
    )

}

export function getRegion(){

    return request.get(
        '/statistics/region'
    )

}

export function getTop(){

    return request.get(
        '/statistics/top'
    )

}
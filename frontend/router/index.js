import {createRouter,createWebHistory}
from 'vue-router'

import Login from '../src/views/Login.vue'
import Register from '../src/views/Register.vue'
import Home from '../src/views/Home.vue'
import MovieList from '../src/views/MovieList.vue'
import Favorite from '../src/views/Favorite.vue'
import Statistics from '../src/views/Statistics.vue'

const routes = [

{
path:'/',
redirect:'/login'
},

{
path:'/login',
component:Login
},

{
path:'/register',
component:Register
},

{
path:'/home',
component:Home
},

{
path:'/movies',
component:MovieList
},

{
path:'/favorite',
component:Favorite
},

{
path:'/statistics',
component:Statistics
}

]

export default createRouter({
history:createWebHistory(),
routes
})
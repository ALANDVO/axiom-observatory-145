import './style.css'
import { create } from '@stylexjs/stylex'
import React from 'react'
import { render } from 'react-dom'

const rootStyle = create('root')

const appElement = document.getElementById('app')
if (appElement) {
  render(
    React.createElement('div', { className: rootStyle }),
    appElement
  )
}
